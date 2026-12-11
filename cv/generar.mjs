/* Genera cv-xabier-mauleon.pdf a partir de cv/cv.html.
   Uso:  node cv/generar.mjs
   Necesita Playwright con Chromium (ver cv/README.md). */

import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import path from 'node:path';

// createRequire resuelve Playwright tanto si esta instalado en la
// carpeta como si lo esta de forma global en la maquina.
const { chromium } = createRequire(import.meta.url)('playwright');

const aqui    = path.dirname(fileURLToPath(import.meta.url));
const fuente  = path.join(aqui, 'cv.html');
const destino = path.join(aqui, '..', 'cv-xabier-mauleon.pdf');

const navegador = await chromium.launch();
const pagina    = await navegador.newPage();

await pagina.goto('file://' + fuente, { waitUntil: 'load' });
await pagina.evaluate(() => document.fonts.ready);

// La hoja se compone a 1,5x y se imprime a A4 con factor 2/3.
await pagina.pdf({
  path: destino,
  format: 'A4',
  preferCSSPageSize: true,   // A4 exacto: evita la rendija sin pintar del borde
  scale: 2 / 3,
  printBackground: true,
  margin: { top: 0, right: 0, bottom: 0, left: 0 },
});

await navegador.close();
console.log('PDF generado en ' + destino);
