# Guffo Seguridad · Línea de dotación y EPP para México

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
