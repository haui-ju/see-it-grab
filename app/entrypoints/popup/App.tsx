import { Button } from '@/components/ui/button';

function App() {
  return (
    <main className="flex w-96 flex-col items-center gap-3 p-6">
      <h1 className="text-xl font-semibold">See It Grab</h1>
      <p className="text-sm text-muted-foreground">Lo viste, chápalo</p>
      <Button disabled>Grab</Button>
    </main>
  );
}

export default App;
