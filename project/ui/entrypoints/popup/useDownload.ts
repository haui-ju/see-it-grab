import { useEffect, useState } from 'react';

import { DOWNLOAD_KEY, type Download, type PopupMessage } from '@/lib/messages';

const send = <T>(message: PopupMessage): Promise<T> => browser.runtime.sendMessage(message);

export function useDownload() {
  /** null mientras se comprueba. */
  const [installed, setInstalled] = useState<boolean | null>(null);
  const [download, setDownload] = useState<Download>({ status: 'idle' });

  useEffect(() => {
    void send<boolean>({ type: 'check' }).then(setInstalled);

    void browser.storage.session.get(DOWNLOAD_KEY).then((stored) => {
      const current = stored[DOWNLOAD_KEY] as Download | undefined;
      if (current) setDownload(current);
    });

    const onChange = (changes: Record<string, { newValue?: unknown }>) => {
      const next = changes[DOWNLOAD_KEY]?.newValue as Download | undefined;
      if (next) setDownload(next);
    };
    browser.storage.session.onChanged.addListener(onChange);
    return () => browser.storage.session.onChanged.removeListener(onChange);
  }, []);

  const start = (url: string) => void send({ type: 'download', url });

  return { installed, download, start };
}
