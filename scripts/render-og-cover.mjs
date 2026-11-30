// Renderiza public/assets/og-cover.source.html a public/assets/og-cover.png (1280x640).
//
// Corre con el Playwright que ya trae Trindade, para no agregar una dependencia de navegador al portafolio:
//   node scripts/render-og-cover.mjs
//
// La fuente vive en el repositorio justamente para que esto sea repetible: la portada anterior se generó en una
// sesión que no dejó el generador, y actualizar la versión obligaba a rehacer el PNG a mano.
import { chromium } from '/home/wilkin/proyectos/Trindade/node_modules/playwright-core/index.mjs';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { dirname, join } from 'node:path';

const here = dirname(fileURLToPath(import.meta.url));
const root = join(here, '..');
const source = join(root, 'public', 'assets', 'og-cover.source.html');
const output = join(root, 'public', 'assets', 'og-cover.png');

const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 1280, height: 640 }, deviceScaleFactor: 1 });
  await page.goto(pathToFileURL(source).href, { waitUntil: 'load' });
  await page.screenshot({ path: output, type: 'png', clip: { x: 0, y: 0, width: 1280, height: 640 } });
  console.log(`og-cover.png generado desde ${source}`);
} finally {
  await browser.close();
}
