import {
  DOWNLOAD_KEY,
  HOST_NAME,
  type Download,
  type HostMessage,
  type PopupMessage,
} from '@/lib/messages';

const PING_TIMEOUT_MS = 5000;

// El background es dueño de la conexión: así la descarga sigue aunque se cierre el popup.
export default defineBackground(() => {
  let port: ReturnType<typeof browser.runtime.connectNative> | null = null;
  let activeId: string | null = null;
  let waitingPong: ((alive: boolean) => void)[] = [];

  const save = (download: Download) =>
    browser.storage.session.set({ [DOWNLOAD_KEY]: download });

  const load = async (): Promise<Download> => {
    const stored = await browser.storage.session.get(DOWNLOAD_KEY);
    return (stored[DOWNLOAD_KEY] as Download | undefined) ?? { status: 'idle' };
  };

  const answerPings = (alive: boolean) => {
    waitingPong.forEach((resolve) => resolve(alive));
    waitingPong = [];
  };

  // Cerramos la conexión cuando no hay nada en curso, para que el script termine.
  const disconnectIfIdle = () => {
    if (activeId || waitingPong.length) return;
    port?.disconnect();
    port = null;
  };

  async function onHostMessage(message: HostMessage) {
    if (message.type === 'log') {
      console.log('[python]', message.message);
      return;
    }
    if (message.type === 'pong') {
      console.log('[extensión] el script local responde');
      answerPings(true);
    } else if ((message.type === 'done' || message.type === 'error') && message.id === activeId) {
      const current = await load();
      const url = current.status === 'idle' ? '' : current.url;
      activeId = null;
      console.log('[extensión] resultado:', message);
      await save(
        message.type === 'done'
          ? { status: 'done', id: message.id, url, file: message.file }
          : { status: 'error', id: message.id, url, message: message.message },
      );
    }
    disconnectIfIdle();
  }

  function connect() {
    if (port) return port;
    const opened = browser.runtime.connectNative(HOST_NAME);
    opened.onMessage.addListener((message) => void onHostMessage(message as HostMessage));
    opened.onDisconnect.addListener(async () => {
      console.warn('Script local desconectado:', browser.runtime.lastError?.message);
      port = null;
      answerPings(false);
      if (!activeId) return;
      activeId = null;
      const current = await load();
      if (current.status !== 'downloading') return;
      await save({
        status: 'error',
        id: current.id,
        url: current.url,
        message: 'Se perdió la conexión con el script local.',
      });
    });
    port = opened;
    return opened;
  }

  /** true si el script local está instalado y responde. */
  function check(): Promise<boolean> {
    return new Promise((resolve) => {
      const timer = setTimeout(() => answerPings(false), PING_TIMEOUT_MS);
      waitingPong.push((alive) => {
        clearTimeout(timer);
        resolve(alive);
      });
      connect().postMessage({ type: 'ping' });
    });
  }

  async function download(url: string) {
    if (activeId) return; // por ahora, una descarga a la vez
    const id = crypto.randomUUID();
    activeId = id;
    console.log('[extensión] pidiendo descarga:', url);
    await save({ status: 'downloading', id, url });
    connect().postMessage({ type: 'download', id, url });
  }

  // Si el navegador reinició el background, una descarga "en curso" ya no existe.
  const ready = load().then(async (current) => {
    if (current.status !== 'downloading' || activeId) return;
    await save({ ...current, status: 'error', message: 'La descarga se interrumpió.' });
  });

  browser.runtime.onMessage.addListener((message: PopupMessage, _sender, sendResponse) => {
    void ready.then(async () => {
      if (message.type === 'check') {
        sendResponse(await check());
      } else {
        await download(message.url);
        sendResponse(true);
      }
    });
    return true; // la respuesta llega después
  });
});
