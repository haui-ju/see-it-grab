import tailwindcss from '@tailwindcss/vite';
import { defineConfig } from 'wxt';

// See https://wxt.dev/api/reference/wxt/interfaces/inlineconfig.html
export default defineConfig({
  modules: ['@wxt-dev/module-react'],
  manifest: {
    name: 'See It Grab',
    description: 'Descarga video y audio pegando un link.',
  },
  vite: () => ({
    plugins: [tailwindcss()],
  }),
});
