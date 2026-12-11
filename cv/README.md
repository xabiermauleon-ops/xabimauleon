# El CV

`cv.html` es la fuente. `cv-xabier-mauleon.pdf`, en la raíz del repositorio,
es lo que sale de ella. Antes el PDF era lo único que existía y su código se
perdió: por eso ahora el documento vive aquí y el PDF se genera.

## Generar el PDF

```
node cv/generar.mjs
```

Escribe `cv-xabier-mauleon.pdf` en la raíz, que es el que enlaza el pie del
sitio. El comando necesita Node y Playwright con Chromium:

```
npm install -g playwright
npx playwright install chromium
```

El guion resuelve Playwright esté instalado donde esté, global o en una
carpeta `node_modules` al lado. No hay `package.json` a propósito: Netlify
publica la raíz del repositorio sin paso de compilación y un `package.json`
ahí le haría creer que sí lo hay.

## Cómo está hecho

La hoja se compone a 1,5x —1190,55 × 1683,75 px, que es un A4 a 144 ppp— y se
imprime a A4 con factor 2/3. Es lo que hacía el documento original y la razón
de que los cuerpos sean números redondos: 16, 20,8, 40, 68 y 86. Si se
compusiera a tamaño final, cada cuerpo sería un decimal feo.

El color vive en tres variables: `--oscuro` #0C0B0A, `--topo` #887D72 y
`--crema` #FBF1EC, que es el único color de texto. La jerarquía no se hace con
más colores sino con tres opacidades sobre el crema: 74,1% el cuerpo, 50,2%
los rótulos y las fechas, 23,9% los filetes.

La marca XMP es un solo trazado SVG declarado una vez como `<symbol>` y
colocado dos veces: en topo al pie de la primera hoja y en crema al 3,8% como
marca de agua de la segunda. Cada colocación es un recorte con la pieza
escalada dentro, sin proporción fija, igual que en el documento original.

Los titulares grandes llevan `letter-spacing: -.047em`. Sin ese ajuste el
«/Digital product» se sale del margen derecho.

## Las tipografías

Host Grotesk en tres pesos —400, 500 y 600— en `tipografias/`, en subconjunto
latino y formato woff2: 41 kB en total. Vienen del paquete `@fontsource/host-grotesk`,
que son los mismos archivos que sirve Google Fonts. Están en el repositorio a
propósito: Google Fonts no siempre es alcanzable desde donde se genera el PDF,
y un CV que depende de la red para componerse es un CV que un día sale mal.
Licencia SIL Open Font en `tipografias/LICENCIA-host-grotesk.txt`.

## Al editar

El contenido es HTML normal; los puestos son `<article class="puesto">` y los
logros `<li class="hito">`, con el cliente en `<b>`. Después de tocar el texto,
mirar el pie de la primera hoja: el remate topo empieza a 923 px del borde
superior y el texto no debe llegar hasta ahí.
