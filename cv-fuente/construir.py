# -*- coding: utf-8 -*-
"""Genera el CV en HTML y lo renderiza a PDF A4. Medidas tomadas del PDF original."""
import base64, pathlib, sys, html
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import datos as D

FONDOS = pathlib.Path("/home/claude/cv/fuente")
FUENTES = pathlib.Path("/home/claude/muestra/node_modules/@fontsource/host-grotesk/files")
SALIDA  = pathlib.Path("/home/claude/cv/fuente")

def caras():
    o=[]
    for peso in (300,400,500,600):
        p = FUENTES/f"host-grotesk-latin-{peso}-normal.woff2"
        if p.exists():
            o.append("@font-face{font-family:'Host Grotesk';font-weight:%d;font-style:normal;"
                     "src:url(data:font/woff2;base64,%s) format('woff2')}"
                     % (peso, base64.b64encode(p.read_bytes()).decode()))
    return "\n".join(o)

e = lambda t: html.escape(t, quote=False)

def fondo(n):
    d = (FONDOS/f"fondo{n}.svg").read_bytes()
    return "data:image/svg+xml;base64," + base64.b64encode(d).decode()

def rotulo(n, t):
    return f'<p class="rot r{n}">({n}) {e(t)}</p>'

def bloque_rol(r):
    pts = "".join(
        f'<p class="pt">{f"<b>{e(g)}</b> " if g else ""}{e(txt)}</p>'
        for g, txt in r["puntos"])
    return (f'<div class="rol"><div class="rt"><span class="rn">{e(r["rol"])}</span>'
            f'<span class="rf">{e(r["fechas"])}</span></div>'
            f'<p class="rd">{e(r["donde"])}</p><div class="pts">{pts}</div></div>')

def par(a, b, c=None):
    return (f'<div class="par"><div class="pt1"><span class="pn">{e(a)}</span>'
            f'<span class="pf">{e(b)}</span></div>'
            + (f'<p class="pd">{e(c)}</p>' if c else '') + '</div>')

def rejilla(items, clase):
    return f'<div class="rej {clase}">' + "".join(items) + '</div>'

pag1 = (
  '<header><div><p class="nom">' + e(D.CABECERA["nombre"]) + '</p>'
  '<p class="tit">' + e(D.CABECERA["titulo"]) + '</p></div>'
  '<div class="cto">' + "".join(f'<p>{e(c)}</p>' for c in D.CABECERA["contacto"]) + '</div></header>'
  + rotulo(1, "Profile")
  + f'<p class="perfil">{e(D.PERFIL)}</p>'
  + f'<div class="marca"><span>{e(D.MARCA[0])}</span><span>{e(D.MARCA[1])}</span></div>'
  + rotulo(2, "What I am doing now")
  + '<div class="roles">' + "".join(bloque_rol(r) for r in D.AHORA) + '</div>'
)

pag2 = ('<div class="col2">'
  + rotulo(3, "Career")
  + '<p class="titular">More experience</p>'
  + rejilla([par(a, f_, d) for a, f_, d in D.CARRERA], "rejA")
  + rotulo(4, "Education and certifications")
  + rejilla([par(a, f_, d) for a, f_, d in D.FORMACION], "rejB")
  + rotulo(5, "What I bring")
  + rejilla([f'<div class="par"><p class="pn">{e(a)}</p><p class="pd">{e(b)}</p></div>'
             for a, b in D.APORTO], "rejC")
  + '</div>'
  + f'<div class="cierre"><p class="ct">{e(D.CIERRE[0])}</p><p class="cc">{e(D.CIERRE[1])}</p></div>'
)

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
@page{size:595.92pt 842.88pt;margin:0}
body{font-family:'Host Grotesk',Helvetica,Arial,sans-serif;color:#FBF1EC;
     -webkit-font-smoothing:antialiased;font-weight:300}
.hoja{width:595.92pt;height:842.88pt;position:relative;overflow:hidden;
      background-size:595.92pt 842.88pt;background-repeat:no-repeat}
.hoja+.hoja{page-break-before:always}
.hoja>*{position:absolute;left:39.7pt;width:516.2pt}

/* --- cabecera --- */
header{top:33.5pt;display:flex;justify-content:space-between;align-items:flex-start}
.nom{font-size:9.6pt;font-weight:600;line-height:11.4pt}
.tit{font-size:8.2pt;font-weight:300;line-height:11.4pt}
.cto{text-align:right}
.cto p{font-size:8.2pt;font-weight:300;line-height:11.3pt}

.rot{font-size:8pt;font-weight:300;line-height:9.5pt}
.r1{top:128pt}  .r2{top:288pt}
.perfil{top:143pt;font-size:19.99pt;font-weight:300;line-height:23.2pt;letter-spacing:-.013em}
.marca{top:212pt;display:flex;justify-content:space-between;font-size:43pt;
       font-weight:300;line-height:1;letter-spacing:-.02em}
.roles{top:308pt}

/* --- experiencia --- */
.rol{border-top:.7pt solid #FBF1EC;padding-top:9pt}
.rol+.rol{margin-top:9.4pt}
.rt{display:flex;justify-content:space-between;align-items:baseline;gap:10pt}
.rn{font-size:10.39pt;font-weight:500;line-height:11.5pt}
.rf{font-size:7.8pt;font-weight:300;white-space:nowrap}
.rd{font-size:8pt;font-weight:300;line-height:9.5pt;margin-top:3.4pt}
.pts{margin-top:5pt}
.pt{position:relative;padding-left:11.3pt;font-size:8.2pt;font-weight:300;
    line-height:11.3pt;margin-top:3.6pt}
.pt:first-child{margin-top:0}
.pt::before{content:"";position:absolute;left:0;top:5.4pt;width:5.2pt;height:.7pt;background:#FBF1EC}
.pt b{font-weight:600}

/* --- página 2 --- */
.col2{top:34.5pt}
.col2>*{position:static;width:auto}
.titular{font-size:34pt;font-weight:300;line-height:1;letter-spacing:-.02em;margin-top:9pt}
.rej{display:grid;grid-template-columns:240.7pt 240.7pt;column-gap:34.6pt;row-gap:7.6pt}
.rejA{margin-top:44.5pt} .rejB{margin-top:10.5pt} .rejC{margin-top:10.5pt}
.r4{margin-top:33pt} .r5{margin-top:34pt}
.par{border-top:.7pt solid rgba(251,241,236,.5);padding-top:9.4pt}
.pt1{display:flex;justify-content:space-between;align-items:baseline;gap:8pt}
.pn{font-size:9.4pt;font-weight:500;line-height:11pt}
.pf{font-size:7.4pt;font-weight:300;white-space:nowrap}
.pd{font-size:7.6pt;font-weight:300;line-height:9.6pt;margin-top:1.6pt;opacity:.82}
.rejC .pd{margin-top:2.6pt}

.cierre{top:659pt;border-top:.7pt solid rgba(251,241,236,.55);padding-top:22pt}
.ct{font-size:34pt;font-weight:300;line-height:1;letter-spacing:-.02em}
.cc{font-size:9pt;font-weight:300;margin-top:11pt}
"""

doc = ("<!doctype html><meta charset='utf-8'><title>Xabier Mauleón — CV</title>"
       f"<style>{caras()}\n{CSS}</style>"
       f"<div class='hoja' style=\"background-image:url({fondo(1)})\">{pag1}</div>"
       f"<div class='hoja' style=\"background-image:url({fondo(2)})\">{pag2}</div>")
SALIDA.joinpath("cv.html").write_text(doc, encoding="utf-8")
print("cv.html generado ·", len(doc)//1024, "KB")
