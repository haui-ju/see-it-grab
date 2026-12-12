import tailwindcss from '@tailwindcss/vite';
import { defineConfig } from 'wxt';

// Clave pública que fija el ID de la extensión (mdddbemfajkohgfiojddkagdkklkgmke).
// scripts/install.sh autoriza ese ID: si cambias la clave, cambia también el script.
const EXTENSION_KEY =
  'MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEArWv9PiNh63CjC4M0iwKJI0FfE5NKsOt0+ZH/QWrluq+xvaUcjaDARLJ3TQA+bKTRs58JRqG/2ALfsMF1QLBIzyYrYSSrpzeOdVdzUGdBorXZH3/bH2TzS/uUNzWRFZ0L+hhChOtiycno+jWwm3VijSbeiRUiMM3IewNoxbx09IAd7PKO5w5+mgDu5FHz3OB/JF0kn5/pegaFrZiX0K3k7jK4/rUgrEAmlyvKtQJp1JFsGTWxXKJC6yu8SrQOWG/pa4bg/1P98r9TOSZ6BUth7cvHH7qcjyag4olU8ZLVDNg7AwcARdWzKBwJDlYEFM7NFmptx4HxZsmes9h/WuuKqwIDAQAB';

// See https://wxt.dev/api/reference/wxt/interfaces/inlineconfig.html
export default defineConfig({
  modules: ['@wxt-dev/module-react'],
  manifest: {
    name: 'See It Grab',
    description: 'Descarga video y audio pegando un link.',
    key: EXTENSION_KEY,
    permissions: ['nativeMessaging', 'storage'],
  },
  vite: () => ({
    plugins: [tailwindcss()],
  }),
});
