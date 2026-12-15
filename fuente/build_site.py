import json, base64, io, os, shutil, re, markdown
src=open("build.py",encoding="utf-8").read().split("HTML=open")[0]
exec(src)
shutil.rmtree("guffo-mapa-referentes",ignore_errors=True)
ROOT="guffo-seguridad-mexico"; shutil.rmtree(ROOT,ignore_errors=True); os.makedirs(ROOT+"/imagenes")
DIAG={"ruta":"originales/ruta-leon-eeuu.png","escalera":"originales/escalera-precios.png","torta":"originales/torta-segmentos.png"}
INL={}
for k,p in IM.items():
    im=Image.open(p).convert("RGB"); im.thumbnail((360,360)); im.save(f"{ROOT}/imagenes/{k}.jpg",quality=82)
for k,p in DIAG.items():
    shutil.copy(p,f"{ROOT}/imagenes/{k}.png"); INL[k]="data:image/png;base64,"+base64.b64encode(open(p,"rb").read()).decode()
def n(v,d=0):
    s=f"{v:,.{d}f}"; return s.replace(",","X").replace(".",",").replace("X",".")
def tabla(pid,tipo=None,inline=False):
    p=[x for x in DATA["paises"] if x["id"]==pid][0]; tn={t["id"]:t["nombre"] for t in DATA["tipos"]}
    rows=[x for x in p["modelos"] if ((tipo is None and x["sel"]) or x["tipo"]==tipo)]
    h=f'<table><thead><tr><th>Ref</th><th>Marca</th><th>Material</th><th>Foto</th><th class="n">{p["moneda"]}</th><th class="n">USD</th></tr></thead><tbody>'
    for x in rows:
        ref=(tn[x["tipo"]]+" · "+x["modelo"]) if tipo is None else x["modelo"]
        img=""
        if x["img"]:
            s=B64[x["img"]] if inline else f'imagenes/{x["img"]}.jpg'
            img=f'<img class="thumb" src="{s}" alt="{x["marca"]} {x["modelo"]}" loading="lazy">'
        pr="—" if x["precio"] is None else n(x["precio"]); us="—" if x["precio"] is None else n(x["precio"]/p["tasa"],2)
        h+=f'<tr><td>{ref}</td><td>{x["marca"]}</td><td>{x["material"]}</td><td>{img}</td><td class="n">{pr}</td><td class="n">{us}</td></tr>'
    return '<div class="scroll">'+h+"</tbody></table></div>"
MAPA_HTML='''<p>El árbol empieza por país. En cada modelo hay dos casillas. <strong>Global</strong> marca el mejor modelo de ese país para ese tipo de bota. <strong>Plan México</strong> marca el referente único de ese tipo, el que vamos a buscar con proveeduría; solo puede haber uno por tipo entre todos los países. Cada país abre con un <strong>cuadro de marcas</strong> que muestra quién tiene cada tipo. En cada marca y en cada modelo hay un campo para anotar sus <strong>dolores</strong>: las quejas que se ven en redes y reseñas de ese país.</p>
<div class="mapa"><div class="panel"><h3>Árbol</h3><p class="hint">País → tipo de bota → marca → modelo.</p><div id="arbol"></div></div>
<div class="panel plan"><h3>Plan México</h3><p class="hint">El referente único de cada tipo: lo que vamos a buscar con proveeduría.</p><div id="plan"></div></div>
<div class="panel"><h3>Estructura global</h3><p class="hint">El mejor modelo de cada país por tipo de bota. La celda en naranja es la que pasó al Plan México.</p><div id="global"></div>
<div class="acciones"><button class="b p" id="copiar">Copiar como Markdown</button><button class="b" id="bajar">Descargar selección</button><button class="b" id="limpiar">Volver a la selección inicial</button></div><div id="aviso" aria-live="polite"></div></div></div><p class="hint" id="pie"></p>'''
md=open("contenido.md",encoding="utf-8").read()
secs=re.split(r"(?m)^## ",md)[1:]
def render(inline):
    body="";toc=[]
    for i,s in enumerate(secs,1):
        head,rest=s.split("\n",1); m_=re.match(r"(.*?)\s*\{#(.+?)\}",head); title,sid=m_.group(1),m_.group(2); toc.append((i,title,sid))
        html=markdown.markdown(rest,extensions=["tables"])
        html=html.replace("<table>",'<div class="scroll"><table>').replace("</table>","</table></div>")
        html=html.replace("<p>TABLA:co</p>",tabla("co",None,inline)).replace("<p>TABLA:mx-soldador</p>",tabla("mx","soldador",inline)).replace("<p>MAPA</p>",MAPA_HTML).replace("<p>DOLORES</p>",'<div class="panel"><div id="lista-dolores"></div></div><p class="hint">Se llena solo con lo que se anote en el <a href="#mapa">mapa de referentes</a>.</p>')
        for k in DIAG: html=html.replace(f'src="IMG:{k}"',f'src="{INL[k] if inline else "imagenes/"+k+".png"}" class="fig"')
        html=re.sub(r'<a href="http',r'<a target="_blank" rel="noopener" href="http',html)
        wide=" wide" if sid in("mapa",) else ""
        body+=f'<section id="{sid}" class="sec{wide}" data-plan="1"><p class="num">Plan 1 · tema {i:02d} de {len(secs)}</p><h2>{title}</h2>{html}</section>\n'
    lis="".join(f'<li{" class=dest" if sid=="mapa" else ""}><a href="#{sid}"><span>{i:02d}</span>{t}{"<em>El más importante</em>" if sid=="mapa" else ""}</a></li>' for i,t,sid in toc)
    def grupo(n,t,sub,inner): return f'<details class="grupo"><summary><b>Plan {n}</b><h3>{t}</h3><i>{sub}</i></summary><ol>{inner}</ol></details>'
    toch=(grupo(1,"Plan de negocio: definición de las referencias a trabajar",f"{len(toc)} puntos",lis)
      +grupo(2,"Plan de estructuración de canales","Temario por construir",'<li><a class="porhacer" href="#plan-canales">Temario por construir. Sale cuando cerremos el plan 1.</a></li>')
      +grupo(3,"Plan de ventas y escalamiento de ventas","Temario por construir",'<li><a class="porhacer" href="#plan-ventas">Temario por construir. Sale después del plan de canales.</a></li>'))
    body+=('<section class="sec" id="plan-canales"><p class="num">Plan 2</p><h2>Plan de estructuración de canales</h2><p>Temario por construir. Sale de lo que quede definido en el plan 1: las referencias, el Plan México y los dolores.</p></section>'
      +'<section class="sec" id="plan-ventas"><p class="num">Plan 3</p><h2>Plan de ventas y escalamiento de ventas</h2><p>Temario por construir. Sale después del plan de canales.</p></section>')
    d=json.loads(json.dumps(DATA))
    for p in d["paises"]:
        for x in p["modelos"]:
            if x["img"]: x["img"]=B64[x["img"]] if inline else f'imagenes/{x["img"]}.jpg'
    datos="window.MAPA = "+json.dumps(d,ensure_ascii=False,indent=1)+";\n"
    portada_imgs="".join(f'<img src="{B64[k] if inline else "imagenes/"+k+".jpg"}" alt="">' for k in ["alpaca-soldador","alpaca-ingeniero","alpaca-operario-822","kondor-blanca","croydon-workman-amarilla"])
    tpl=open("sitio.html",encoding="utf-8").read()
    js=open("mapa.js",encoding="utf-8").read()
    return tpl.replace("{{TOC}}",toch).replace("{{BODY}}",body).replace("{{PORTADA}}",portada_imgs).replace("{{JS}}",js), datos
h,datos=render(False)
open(ROOT+"/index.html","w",encoding="utf-8").write(h.replace("<!--DATOS-->",'<script src="datos.js"></script>'))
open(ROOT+"/datos.js","w",encoding="utf-8").write(datos)
shutil.copy("contenido.md",ROOT+"/contenido.md")
h2,d2=render(True)
open("guffo-seguridad-mexico-vista.html","w",encoding="utf-8").write(h2.replace("<!--DATOS-->","<script>"+d2+"</script>"))
open(ROOT+"/README.md","w",encoding="utf-8").write("""# Guffo Seguridad · Línea de dotación y EPP para México

Documento completo del proyecto, navegable: portada, índice, investigación y mapa de referentes.

## Cómo verlo

Abra `index.html` en el navegador. En GitHub, active Pages sobre la rama principal y queda publicado con un enlace para compartir.

## Qué trae

```
guffo-seguridad-mexico/
├── index.html      el documento: portada, índice, secciones y mapa
├── datos.js        países, tipos de bota, marcas, modelos y precios del mapa
├── contenido.md    el texto de las secciones
├── imagenes/       fotos y gráficos
└── README.md
```

## Cómo actualizarlo

- **Agregar un país, una marca o un modelo al mapa:** una línea más en `datos.js`.
- **Páginas:** el documento se ve página por página (portada, índice y una página por tema). Cada tema tiene su propio enlace, por ejemplo `index.html#mapa`.
- **Cambiar el texto:** `contenido.md` es la fuente; `index.html` se genera a partir de ahí, así que un cambio de texto hay que pedirlo para regenerar la página.
- **Fotos:** van en `imagenes/` y se referencian por nombre en `datos.js`.

El mapa tiene dos selecciones: **Global** (el mejor modelo de cada país por tipo) y **Plan México** (un referente único por tipo, para proveeduría).

La selección del mapa se guarda en el navegador de quien la hace. Para compartirla, use "Descargar selección" y suba el archivo al repositorio.
""")
print("ok",len(secs),len(h2))
