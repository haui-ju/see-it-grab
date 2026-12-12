/** Nombre con el que scripts/install.sh registra el script local. */
export const HOST_NAME = 'com.seeitgrab.host';

/** Mensajes que el script local devuelve. */
export type HostMessage =
  | { type: 'pong' }
  | { type: 'log'; id: string; message: string }
  | { type: 'done'; id: string; file: string }
  | { type: 'error'; id: string; message: string };

/** Mensajes que el popup envía al background. */
export type PopupMessage = { type: 'check' } | { type: 'download'; url: string };

/** Estado de la descarga. Vive en storage.session para sobrevivir al cierre del popup. */
export type Download =
  | { status: 'idle' }
  | { status: 'downloading'; id: string; url: string }
  | { status: 'done'; id: string; url: string; file: string }
  | { status: 'error'; id: string; url: string; message: string };

export const DOWNLOAD_KEY = 'download';
