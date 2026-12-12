import { useState, type FormEvent } from 'react';

import { Button } from '@/components/ui/button';

import { useDownload } from './useDownload';

function App() {
  const { installed, download, start } = useDownload();
  const [url, setUrl] = useState('');
  const busy = download.status === 'downloading';

  const onSubmit = (event: FormEvent) => {
    event.preventDefault();
    if (url.trim()) start(url.trim());
  };

  return (
    <main className="flex w-96 flex-col gap-4 p-5">
      <header className="text-center">
        <h1 className="text-xl font-semibold">See It Grab</h1>
        <p className="text-sm text-muted-foreground">Lo viste, chápalo</p>
      </header>

      {installed === false ? (
        <section role="alert" className="rounded-lg border p-4 text-sm">
          <h2 className="mb-1 font-semibold">Falta un paso</h2>
          <p className="text-muted-foreground">
            En la carpeta <code>project</code> ejecuta{' '}
            <code className="rounded bg-muted px-1 text-foreground">pnpm engine:install</code> y vuelve a
            abrir esta ventana.
          </p>
        </section>
      ) : (
        <>
          <form onSubmit={onSubmit} className="flex gap-2">
            <input
              value={url}
              onChange={(event) => setUrl(event.target.value)}
              placeholder="Pega un link"
              aria-label="Link del video"
              autoFocus
              className="h-9 min-w-0 flex-1 rounded-md border border-input bg-transparent px-3 text-sm outline-none focus-visible:border-ring"
            />
            <Button type="submit" disabled={!installed || busy || !url.trim()}>
              Grab
            </Button>
          </form>

          <div aria-live="polite" className="text-sm break-words">
            {download.status === 'downloading' && (
              <p className="animate-pulse text-muted-foreground">Descargando...</p>
            )}
            {download.status === 'done' && (
              <>
                <p className="font-semibold">Grabbed!</p>
                <p className="text-muted-foreground">{download.file}</p>
              </>
            )}
            {download.status === 'error' && <p className="text-destructive">{download.message}</p>}
          </div>
        </>
      )}
    </main>
  );
}

export default App;
