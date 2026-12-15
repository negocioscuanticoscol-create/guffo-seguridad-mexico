(function(){
var D=window.MAPA, CLAVE="guffo-mapa-seleccion-v4", S={g:{},p:{},d:{}}, abiertos={};
function id(p,x){return p.id+"|"+x.tipo+"|"+x.marca+"|"+x.modelo}
function inicial(){var g={};D.paises.forEach(function(p){p.modelos.forEach(function(x){if(x.sel)g[id(p,x)]=true})});return {g:g,p:{},d:{}}}
function cargar(){try{var r=localStorage.getItem(CLAVE);if(r){var o=JSON.parse(r);if(o&&o.g&&o.p){o.d=o.d||{};return o}}}catch(e){}return inicial()}
function guardar(){try{localStorage.setItem(CLAVE,JSON.stringify(S))}catch(e){}}
function num(v,dec){return v.toLocaleString("es-CO",{minimumFractionDigits:dec,maximumFractionDigits:dec})}
function usd(p,v){return v==null?null:v/p.tasa}
function tusd(p,x){return x.precio==null?"sin precio":"USD "+num(usd(p,x.precio),2)}
function el(t,c,txt){var e=document.createElement(t);if(c)e.className=c;if(txt!=null)e.textContent=txt;return e}
function global(p,t){return p.modelos.filter(function(x){return x.tipo===t&&S.g[id(p,x)]})[0]||null}
function nglobal(p){return p.modelos.filter(function(x){return S.g[id(p,x)]}).length}
function plan(t){var k=S.p[t],r=null;if(k)D.paises.forEach(function(p){p.modelos.forEach(function(x){if(id(p,x)===k)r={p:p,x:x}})});return r}
function marcarGlobal(p,x,on){p.modelos.forEach(function(y){if(y.tipo===x.tipo)delete S.g[id(p,y)]});if(on)S.g[id(p,x)]=true;else if(S.p[x.tipo]===id(p,x))delete S.p[x.tipo]}
function marcarPlan(p,x,on){if(on){S.p[x.tipo]=id(p,x);marcarGlobal(p,x,true)}else delete S.p[x.tipo]}
function dolor(clave,rotulo){var w=el("label","dolor");w.appendChild(el("span",null,rotulo));var t=document.createElement("textarea");t.rows=1;t.placeholder="Anotar aquí las quejas que se ven en redes y reseñas";t.value=S.d[clave]||"";t.oninput=function(){if(t.value.trim())S.d[clave]=t.value;else delete S.d[clave];guardar()};t.onchange=function(){pintarGlobal();pintarPlan();pintarDolores()};w.appendChild(t);return w}
function dol(p,x){return [S.d["m|"+id(p,x)],S.d["b|"+p.id+"|"+x.marca]].filter(Boolean).join(" / ")}
function cob(p,mk,t){if(p.modelos.some(function(x){return x.marca===mk&&x.tipo===t}))return 2;var m=(p.marcas||{})[mk];return m&&m[t]||0}
function marcasDe(p){var l=[];p.modelos.forEach(function(x){if(l.indexOf(x.marca)<0)l.push(x.marca)});Object.keys(p.marcas||{}).forEach(function(k){if(l.indexOf(k)<0)l.push(k)});return l}
function cuadro(p){var d=rama("tipo cuadro",p.id+"|cuadro","Cuadro de marcas: quién tiene qué",el("span","count",marcasDe(p).length+" marcas"),true);
 d.appendChild(el("p","vacio","● tiene el tipo (visto en tienda o buscador) · ○ por confirmar · vacío: no encontrado"));
 var sc=el("div","scroll"),tb=el("table","cob"),h=el("tr");h.appendChild(el("th",null,"Marca"));D.tipos.forEach(function(t){h.appendChild(el("th",null,t.corto))});tb.appendChild(h);
 marcasDe(p).forEach(function(mk){var tr=el("tr");tr.appendChild(el("td","tt",mk));D.tipos.forEach(function(t){var c=cob(p,mk,t.id);tr.appendChild(el("td",c===2?"si":c===1?"quiza":null,c===2?"●":c===1?"○":""))});tb.appendChild(tr)});
 sc.appendChild(tb);d.appendChild(sc);return d}
function rama(clase,clave,titulo,cuenta,defecto){var d=el("details",clase);d.open=clave in abiertos?abiertos[clave]:!!defecto;d.ontoggle=function(){abiertos[clave]=d.open};var s=el("summary",null,titulo);if(cuenta)s.appendChild(cuenta);d.appendChild(s);return d}
function casilla(clase,texto,on,fn){var l=el("label","chk "+clase+(on?" on":"")),i=document.createElement("input");i.type="checkbox";i.checked=on;i.onchange=function(){fn(i.checked)};l.appendChild(i);l.appendChild(document.createTextNode(texto));return l}
function pintarArbol(){var a=document.getElementById("arbol");a.textContent="";
 D.paises.forEach(function(p){var ne=nglobal(p);
  var dp=rama("pais",p.id,p.nombre,el("span","count"+(ne?" on":""),ne+" de "+D.tipos.length+" tipos con referente · "+marcasDe(p).length+" marcas · "+p.modelos.length+" modelos"),false);
  dp.appendChild(el("p","vacio",p.precio+", en "+p.moneda+"."+(p.moneda==="USD"?"":" Dólar a "+num(p.tasa,p.tasa<10?4:2)+" "+p.moneda+".")));
  dp.appendChild(cuadro(p));
  D.tipos.forEach(function(t){var ms=p.modelos.filter(function(x){return x.tipo===t.id}),k=p.id+"|"+t.id,g=global(p,t.id);
   var todas=marcasDe(p).filter(function(mk){return cob(p,mk,t.id)>0});
   var d=rama("tipo",k,t.nombre,el("span","count"+(g?" on":""),(g?g.marca+" · ":"")+todas.length+" marca"+(todas.length===1?"":"s")+" · "+ms.length+" modelo"+(ms.length===1?"":"s")),false);
   if(p.terminos&&p.terminos[t.id])d.appendChild(el("p","vacio busca","En "+p.nombre+" se busca como: «"+p.terminos[t.id]+"»"));
   if(!todas.length)d.appendChild(el("p","vacio","Ninguna marca encontrada todavía en "+p.nombre+"."));
   var marcas=[];ms.forEach(function(x){if(marcas.indexOf(x.marca)<0)marcas.push(x.marca)});
   marcas.forEach(function(mk){var de=ms.filter(function(x){return x.marca===mk}),km=k+"|"+mk;
    var dm=rama("marca",km,mk,null,de.some(function(x){return S.g[id(p,x)]}));
    dm.appendChild(dolor("b|"+p.id+"|"+mk,"Dolores de "+mk+" en "+p.nombre));
    de.forEach(function(x){var esG=!!S.g[id(p,x)],esP=S.p[x.tipo]===id(p,x),l=el("div","modelo"+(esG?" g":"")+(esP?" p":""));
     function tras(){guardar();abiertos[p.id]=true;abiertos[k]=true;abiertos[km]=true;pintar()}
     if(x.img){var im=el("img","thumb");im.src=x.img;im.alt=x.marca+" "+x.modelo;im.loading="lazy";l.appendChild(im)}else l.appendChild(el("span","thumb nofoto","sin foto"));
     var b=el("span");b.appendChild(el("div","mn",x.modelo));var mm=el("div","mm");mm.appendChild(document.createTextNode([x.material,x.nota].filter(Boolean).join(" · ")));
     if(x.url){if(mm.textContent)mm.appendChild(document.createTextNode(" · "));var lk=el("a",null,"ver fuente");lk.href=x.url;lk.target="_blank";lk.rel="noopener";mm.appendChild(lk)}b.appendChild(mm);l.appendChild(b);
     var pr=el("span","precio");if(x.precio==null){pr.appendChild(el("small",null,"sin precio"))}else{pr.appendChild(document.createTextNode(num(x.precio,p.moneda==="COP"||p.moneda==="MXN"?0:2)+" "+p.moneda));if(p.moneda!=="USD")pr.appendChild(el("small",null,"USD "+num(usd(p,x.precio),2)))}l.appendChild(pr);
     var cs=el("span","checks");cs.appendChild(casilla("cg","Global",esG,function(on){marcarGlobal(p,x,on);tras()}));cs.appendChild(casilla("cp","Plan México",esP,function(on){marcarPlan(p,x,on);tras()}));l.appendChild(cs);l.appendChild(dolor("m|"+id(p,x),"Dolores de este modelo"));
     dm.appendChild(l)});
    d.appendChild(dm)});
   todas.filter(function(mk){return marcas.indexOf(mk)<0}).forEach(function(mk){var c=cob(p,mk,t.id),km=k+"|"+mk;
    var dm=rama("marca",km,mk,el("span","count"+(c===2?" on":""),c===2?"tiene el tipo · modelo por escoger":"por confirmar"),false);
    dm.appendChild(dolor("b|"+p.id+"|"+mk,"Dolores de "+mk+" en "+p.nombre));d.appendChild(dm)});
   dp.appendChild(d)});
  a.appendChild(dp)})}
function resumen(w,datos){var r=el("div","resumen");datos.forEach(function(a){var d=el("div");d.appendChild(el("b",null,a[0]));d.appendChild(document.createTextNode(a[1]));r.appendChild(d)});w.appendChild(r)}
function pintarGlobal(){var c=document.getElementById("global");c.textContent="";var tot=0;D.paises.forEach(function(p){tot+=nglobal(p)});
 resumen(c,[[tot,"referentes marcados"],[D.paises.filter(function(p){return nglobal(p)>0}).length+" de "+D.paises.length,"países con referentes"]]);
 var sc=el("div","scroll"),tb=el("table","matriz"),h=el("tr");h.appendChild(el("th",null,"Tipo"));D.paises.forEach(function(p){h.appendChild(el("th",null,p.corto))});tb.appendChild(h);
 D.tipos.forEach(function(t){var tr=el("tr");tr.appendChild(el("td","tt",t.nombre));
  D.paises.forEach(function(p){var x=global(p,t.id),td=el("td",x?(S.p[t.id]===id(p,x)?"esplan":null):"vac");
   if(!x)td.textContent="—";else{td.appendChild(el("b",null,x.marca));td.appendChild(el("div",null,x.modelo));td.appendChild(el("small",null,tusd(p,x)));var dd=dol(p,x);if(dd)td.appendChild(el("div","dd","Dolores: "+dd))}tr.appendChild(td)});
  tb.appendChild(tr)});sc.appendChild(tb);c.appendChild(sc)}
function pintarPlan(){var c=document.getElementById("plan");c.textContent="";var e=D.tipos.map(function(t){return {t:t,r:plan(t.id)}}),ok=e.filter(function(o){return o.r});
 var datos=[[ok.length+" de "+D.tipos.length,"tipos definidos"]],cp=ok.filter(function(o){return o.r.x.precio!=null});
 if(cp.length)datos.push(["USD "+num(cp.reduce(function(s,o){return s+usd(o.r.p,o.r.x.precio)},0)/cp.length,2),"precio promedio del referente"]);resumen(c,datos);
 var sc=el("div","scroll"),tb=el("table"),h=el("tr");["Tipo","País","Marca","Modelo","Material","USD","Dolores a resolver"].forEach(function(x,i){h.appendChild(el("th",i===5?"n":null,x))});tb.appendChild(h);
 e.forEach(function(o){var tr=el("tr",o.r?null:"falta");tr.appendChild(el("td",null,o.t.nombre));
  if(!o.r){var td=el("td",null,"Sin escoger");td.colSpan=6;tr.appendChild(td)}else{var x=o.r.x,p=o.r.p;[p.corto,x.marca,x.modelo,x.material||"—"].forEach(function(v){tr.appendChild(el("td",null,v))});tr.appendChild(el("td","n",x.precio==null?"—":num(usd(p,x.precio),2)));tr.appendChild(el("td",null,dol(p,x)||"Por anotar"))}
  tb.appendChild(tr)});sc.appendChild(tb);c.appendChild(sc)}
function markdown(){var s="# Mapa de referentes\n\nActualizado: "+D.actualizado+"\n\n## Plan México: lo que vamos a buscar con proveeduría\n\n| Tipo | País | Marca | Modelo | Material | USD | Dolores |\n| --- | --- | --- | --- | --- | --- | --- |\n";
 D.tipos.forEach(function(t){var r=plan(t.id);s+=r?"| "+t.nombre+" | "+r.p.corto+" | "+r.x.marca+" | "+r.x.modelo+" | "+(r.x.material||"")+" | "+(r.x.precio==null?"sin precio":num(usd(r.p,r.x.precio),2))+" | "+dol(r.p,r.x).replace(/\n/g," ")+" |\n":"| "+t.nombre+" | Sin escoger | | | | | |\n"});
 s+="\n## Estructura global: el mejor modelo de cada país\n\n| Tipo | "+D.paises.map(function(p){return p.corto}).join(" | ")+" |\n| --- |"+D.paises.map(function(){return " --- |"}).join("")+"\n";
 D.tipos.forEach(function(t){s+="| "+t.nombre+" | "+D.paises.map(function(p){var x=global(p,t.id);return x?x.marca+" "+x.modelo+" ("+tusd(p,x)+")":"—"}).join(" | ")+" |\n"});var ks=Object.keys(S.d);if(ks.length){s+="\n## Dolores anotados\n\n";D.paises.forEach(function(p){var vistos={};p.modelos.forEach(function(x){var kb="b|"+p.id+"|"+x.marca;if(S.d[kb]&&!vistos[kb]){vistos[kb]=1;s+="- "+p.corto+" · "+x.marca+": "+S.d[kb].replace(/\n/g," ")+"\n"}var km="m|"+id(p,x);if(S.d[km])s+="- "+p.corto+" · "+x.marca+" "+x.modelo+": "+S.d[km].replace(/\n/g," ")+"\n"})})}return s}
function aviso(t){var a=document.getElementById("aviso");a.textContent=t;setTimeout(function(){if(a.textContent===t)a.textContent=""},4000)}
function bajar(nombre,texto){var u=URL.createObjectURL(new Blob([texto],{type:"text/markdown"}));var a=el("a");a.href=u;a.download=nombre;document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u)},1000)}
document.getElementById("copiar").onclick=function(){var t=markdown();if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(function(){aviso("Copiado.")},function(){bajar("mapa-de-referentes.md",t);aviso("No se pudo copiar; se descargó el archivo.")})}else{bajar("mapa-de-referentes.md",t);aviso("Se descargó el archivo.")}};
document.getElementById("bajar").onclick=function(){bajar("mapa-de-referentes.md",markdown());aviso("Archivo descargado.")};
document.getElementById("limpiar").onclick=function(){S=inicial();guardar();pintar();aviso("Selección inicial restaurada.")};
function pintarDolores(){var c=document.getElementById("lista-dolores");if(!c)return;c.textContent="";c.className="dol";var hay=false;
 D.paises.forEach(function(p){var items=[],vistos={};marcasDe(p).forEach(function(mk){var kb="b|"+p.id+"|"+mk;if(S.d[kb])items.push([mk,"marca",S.d[kb]]);
   p.modelos.filter(function(x){return x.marca===mk}).forEach(function(x){var km="m|"+id(p,x);if(S.d[km])items.push([mk+" · "+x.modelo,D.tipos.filter(function(t){return t.id===x.tipo})[0].nombre,S.d[km]])})});
  if(!items.length)return;hay=true;c.appendChild(el("h4",null,p.nombre));var ul=el("ul");items.forEach(function(i){var li=el("li");li.appendChild(el("b",null,i[0]));li.appendChild(document.createTextNode(" ("+i[1]+"): "+i[2]));ul.appendChild(li)});c.appendChild(ul)});
 if(!hay)c.appendChild(el("p","vacio","Todavía no hay dolores anotados. Abra una marca o un modelo en el mapa y escriba las quejas que vea en sus redes y reseñas."))}
function pintar(){pintarArbol();pintarGlobal();pintarPlan();pintarDolores()}
S=cargar();document.getElementById("pie").textContent="Precios vistos entre el 14 y el 15 de diciembre de 2026. Colombia: los referentes van a precio mayorista sin IVA; las demás opciones, a precio de tienda. Los demás países: tienda en internet. Euro y libra convertidos con la tasa del 7 de diciembre de 2026.";pintar();
})();
