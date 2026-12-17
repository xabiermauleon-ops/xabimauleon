# Fuente del CV

El PDF del CV se genera desde aquí. Antes no existía código fuente y cada
cambio obligaba a editar el PDF glifo a glifo.

## Cómo rehacerlo

    python3 construir.py    # escribe cv.html
    python3 pdf.py          # escribe Xabier-Mauleon-CV.pdf

Después, copiar el PDF a la raíz del repositorio como `cv-xabier-mauleon.pdf`
y desplegar.

## Qué hay aquí

- `datos.py` — todo el contenido. Es lo único que hay que tocar normalmente.
- `construir.py` — el diseño: medidas tomadas del PDF original, en puntos.
- `fondo1.svg`, `fondo2.svg` — fondos y logo, extraídos como vectores del
  PDF original con `pdftocairo -svg`. No se han redibujado.
- `pdf.py` — render a A4 con Chromium.

## Cuidado con

La página 1 tiene que acabar antes de y≈700pt: por debajo empieza el
chevrón y el texto deja de leerse sobre el fondo topo. Si se añade
contenido, comprobar con:

    python3 -c "import pdfplumber;print(pdfplumber.open('Xabier-Mauleon-CV.pdf').pages[0].extract_text_lines()[-1]['bottom'])"

La tipografía es Host Grotesk, embebida desde node_modules de /home/claude/muestra.
