import json, base64, io, os, shutil
from PIL import Image
ROOT="guffo-mapa-referentes"; shutil.rmtree(ROOT,ignore_errors=True); os.makedirs(ROOT+"/imagenes")
U="originales/"; C="originales/"
ficha=Image.open(U+"365c0e2c-image.jpg"); fw,fh=ficha.size
ficha.crop((int(fw*0.05),int(fh*0.10),int(fw*0.53),int(fh*0.34))).save(C+"alpaca-680.png")
IM={"alpaca-soldador":C+"alpaca-soldador.png","alpaca-microfibra":C+"alpaca-microfibra.png","alpaca-ingeniero":C+"alpaca-ingeniero-amarilla.jpg","alpaca-operario-822":C+"alpaca-operario.png","westland-hiker":U+"322449ac-image.png","kondor-indiana":U+"3aa41c5d-image.png","robusta-tenis":U+"1957444a-image.png","alpaca-680":C+"alpaca-680.png","kondor-agropecuaria":C+"kondor-agro.png","croydon-workman-amarilla":U+"ecd19aff-image.png","kondor-blanca":U+"c9da26ac-image.png"}
B64={}
for k,p in IM.items():
    im=Image.open(p).convert("RGB"); im.thumbnail((360,360)); im.save(f"{ROOT}/imagenes/{k}.jpg",quality=82)
    b=io.BytesIO(); im.save(b,"JPEG",quality=80); B64[k]="data:image/jpeg;base64,"+base64.b64encode(b.getvalue()).decode()
ML="https://listado.mercadolibre.com.mx/"
T=[("soldador","Soldador en cuero"),("soldador-micro","Soldador en microfibra"),("soldador-media","Soldador caña media"),("ingeniero","Ingeniero gerente"),("hiking","Ingeniero hiking"),("operario","Operario de construcción"),("tenis","Tenis de trabajo, una pieza"),("capellada","Bota de una pieza"),("agro","Agropecuaria"),("pantanera","Pantanera"),("blanca","Bota blanca de alimentos")]
def m(tipo,marca,modelo,precio,material="",url="",img="",sel=False,nota=""): return dict(tipo=tipo,marca=marca,modelo=modelo,precio=precio,material=material,url=url,img=img,sel=sel,nota=nota)
CO=[m("soldador","Alpaca","Soldador",90000,"Cuero",img="alpaca-soldador",sel=True),
m("soldador-micro","Alpaca","Soldador negra",80000,"Microfibra",img="alpaca-microfibra",sel=True),
m("ingeniero","Alpaca","Ingeniero",85000,"Cuero amarillo",img="alpaca-ingeniero",sel=True,nota="Foto generada con IA; falta la real."),
m("hiking","Westland","Hiker",125000,"Cuero tipo nobuck",img="westland-hiker",sel=True),
m("operario","Alpaca","Operario 822",50000,"Microfibra",img="alpaca-operario-822",sel=True),
m("operario","Kondor","Indiana",60000,"Negro liso",img="kondor-indiana"),
m("tenis","Robusta","Tenis todo en uno",68000,"Sintético grabado",img="robusta-tenis",sel=True),
m("capellada","Alpaca","Deportivo 680",55000,"Tejido de poliéster con refuerzos",img="alpaca-680",sel=True),
m("agro","Kondor","Agropecuaria",75000,"Cuero, suela de caucho",img="kondor-agropecuaria",sel=True),
m("pantanera","Croydon","Workman Oil Resistant amarilla",40000,"PVC",img="croydon-workman-amarilla",sel=True),
m("blanca","Kondor","Jumbo blanca",52000,"Blanca",img="kondor-blanca",sel=True),
m("soldador","Herreros","Bota Soldador café",150000,"","https://www.falabella.com.co/falabella-co/shop/botas-de-seguridad-para-hombre",nota="Precio de tienda, no mayorista."),
m("soldador","Kondor","Indiana soldador",None,""),
m("soldador","Kondor","Bota alta soldador",None,""),
m("ingeniero","Kondor","Dakar tipo ingeniero",None,"Nobuck"),
m("ingeniero","Norseg","NG 570 CT",124900,"","https://www.falabella.com.co/falabella-co/shop/botas-industriales",nota="Precio de tienda, no mayorista."),
m("operario","Terrano","Seguridad 5001",131000,"","https://www.agronegocios.co/finca/modelos-de-botas-para-trabajar-en-el-campo-colombiano-que-se-consiguen-desde-34-000-4542371",nota="Precio de tienda, no mayorista."),
m("operario","Steelpro","Worker marrón",75900,"","https://www.homecenter.com.co/homecenter-co/product/583748/bota-seguridad-worker-marron-talla-43-steelpro/583709/",nota="Precio de tienda, no mayorista."),
m("operario","Kondor","Sigma tridensidad dieléctrica",None,""),
m("tenis","Robusta","Power One corte bajo",None,""),
m("pantanera","Robusta","Pantano",34591,"PVC","https://www.agronegocios.co/finca/modelos-de-botas-para-trabajar-en-el-campo-colombiano-que-se-consiguen-desde-34-000-4542371",nota="Precio de tienda, no mayorista."),
m("pantanera","Croydon","Workman Safety Waterproof negra",94900,"PVC","https://www.falabella.com.co/falabella-co/product/119293773/botas-seguridad-workman-safety-w-proof-negro-croydon-hombre/119293777",nota="Precio de tienda, no mayorista."),
m("pantanera","Croydon","Machita",None,"PVC"),
m("blanca","Croydon","Workman Food Industry blanca",109900,"PVC","https://www.falabella.com.co/falabella-co/shop/botas-de-seguridad-para-hombre",nota="Precio de tienda, no mayorista."),
m("blanca","Croydon","Workman Safety Food Industry blanca",117900,"PVC","https://www.falabella.com.co/falabella-co/shop/botas-de-seguridad-para-hombre",nota="Precio de tienda, no mayorista.")]
MX=[m("soldador","Urrea","Altas temperaturas, casquillo poliamida",1549,"","https://www.homedepot.com.mx/p/urrea-bota-de-seguridad-industrial-para-altas-temperaturas-antiderrapante-con-casquillo-de-poliamida-25-cm-uszh5-177271"),
m("soldador","Riverline","SPS Spark",1385,"Piel",ML+"botas-de-seguridad-cimex"),
m("soldador","Van Vien","Blont, sin agujetas",1239,"",ML+"botas-soldador"),
m("soldador","Stronger Boots","Metatarsal altas temperaturas",1203,"","https://www.mercadolibre.com.mx/tienda/stronger-boots"),
m("soldador","Tepozan","Roper piel con casquillo",1050,"Piel",ML+"botas-de-soldador"),
m("soldador","Sin marca","Petrolera tipo soldador",980,"Piel",ML+"botas-tipo-soldador"),
m("soldador","Fish","Roper soldador, casquillo de acero",880,"Piel",ML+"botas-soldador-con-casquillo",nota="Más de 500 vendidos."),
m("soldador","Cliff","5046, sin agujetas, dieléctrica",799,"Piel",ML+"botas-soldador-con-casquillo"),
m("soldador","Sin marca clara","Herrero 390, cosida",779,"Piel",ML+"botas-soldador-con-casquillo"),
m("soldador","Riffs","Casco soldador sin agujeta",722,"Piel",ML+"botas-con-casquillo-sin-agujetas"),
m("soldador","Shadow","Sin agujetas, ligera",629,"Piel",ML+"botas-de-soldador"),
m("soldador","Triples","508 con polaina",None),
m("soldador","Berrendo","Botín sin agujetas para soldadura",None,"Piel","https://www.construex.com.mx/exhibidores/berrendo/producto/botin_uso_rudo_calzado_industrial_leon"),
m("soldador","Ribers","Soldador dieléctrica",None,"Piel"),
m("ingeniero","Berrendo","157 dieléctrica con casquillo",1430,"Piel",ML+"botas-industriales-con-casquillo"),
m("ingeniero","Van Vien","Euro DX",1278,"",ML+"botas-de-seguridad-van-vien"),
m("ingeniero","Comando","706 Advance",1371,"Piel",ML+"botas-industrial-duramax-estilo-cfe",nota="El más vendido de la marca según prensa local."),
m("ingeniero","Duramax","2505TCDDP piel vacuno",1300,"Piel",ML+"botas-industrial-duramax-estilo-cfe"),
m("ingeniero","Jeep (licencia)","5101 piel, casco dieléctrica",1295,"Piel",ML+"botas-jeep-dielectricas"),
m("ingeniero","Jeep (licencia)","356 café",1549,"Piel",ML+"botas-jeep-dielectricas"),
m("hiking","CAT (licencia)","Surfeit Mid Hiker",2335,"Piel",ML+"botas-jeep-dielectricas"),
m("hiking","CAT (licencia)","Kadet Hiker",2364,"",ML+"botas-de-seguridad-caterpillar"),
m("hiking","Riverline","Spyder SPYG2",1469,"",ML+"botas-dielectricas-hombre",nota="Confirmar que el corte sea tipo hiking."),
m("operario","Duramax","2532FNN monodensidad PU",635,"Piel","https://www.homedepot.com.mx/p/duramax-bota-de-seguridad-dielectrica-antiderrapante-monodensidad-de-pu-con-puntera-de-policarbonato-29-cm-2532fnn-9-164164"),
m("operario","Duramax","2502RGANW borceguí",846,"",ML+"botas-industrial-duramax-estilo-cfe"),
m("operario","Cliff","Pro 5303 cosida",834,"Piel",ML+"botas-dielectricas-hombre"),
m("operario","Van Vien","Dash",1129,"",ML+"bota-de-seguridad-plexofibra-gris-dash"),
m("operario","Duramax","2501FNO piel vacuno",769,"Piel",ML+"botas-industrial-duramax-estilo-cfe"),
m("operario","Nieion","Bota industrial genérica",410,"",ML+"bota",nota="Importada; de las más vendidas en Mercado Libre."),
m("tenis","Van Vien","Isik",1419,"",ML+"zapatos-con-casquillo-poliamida"),
m("tenis","Riverline","Quantum QTM",1499,"",ML+"botas-de-seguridad-cimex"),
m("tenis","Duty Gear","Tenis de seguridad",998,"",ML+"zapatos-con-casquillo-poliamida"),
m("tenis","Comando","1812 Aircushion",None,"","https://www.mercadolibre.com.mx/tienda/comando"),
m("tenis","Berrendo","5001 dieléctrico",None,"","https://www.mercadolibre.com.mx/tienda/berrendo"),
m("capellada","Riverline","Quantum Air",1519,"",ML+"_Container_ao-flagship-moda-botas-y-botines-3",nota="Confirmar el corte."),
m("agro","CAT (licencia)","Holton miel",3899,"Piel, suela de hule",ML+"caterpillar-5054082"),
m("agro","Establo","507 Roper",1519,"Piel","https://www.sears.com.mx/producto/3580559/bota-de-trabajo-establo-507-roper-de-piel/"),
m("agro","New TRS","405 nobuck miel",None,"Nobuck, suela de hule","https://www.bodegaaurrera.com.mx/ip/seguridad-industrial/bota-industrial-de-trabajo-new-trs-405-piel-nobuck-miel-con-casco-poliamida/00046694004064"),
m("pantanera","Pro Rubber","Industrial con casquillo",715,"Hule",ML+"botas-de-caucho-grado-alimenticio"),
m("pantanera","Duramax","5101BSS",650,"PVC",ML+"botas-industrial-duramax-estilo-cfe"),
m("pantanera","Sihpac","PVC jardín y agricultura",299,"PVC",ML+"botas-de-caucho-grado-alimenticio"),
m("blanca","Rhino","Sanitaria blanca",511,"PVC","https://www.mercadolibre.com.mx/pagina/calzado"),
m("blanca","Surtek","Sanitaria blanca",359,"PVC",ML+"botas-de-caucho-grado-alimenticio"),
m("blanca","Duramax","2501FBB borceguí",None,"Piel blanca")]
Z="https://www.zappos.com/"
US=[m("soldador","Timberland PRO","Met Guard 6 pulgadas, casquillo de acero",194.99,"Piel","https://www.bootbarn.com/timberland-pro-6-met-guard-work-boots---steel-toe/050A40.html"),
m("soldador","Timberland PRO","Bannack Met Guard, para metal fundido",285,"Piel resistente a la llama","https://www.timberland.com/en-us/p/timberland-pro/mens-footwear-10171/mens-bannack-met-guard-alloy-toe-work-boot-TB1A27MG214"),
m("soldador","Red Wing","Worx I-Beam 5610 con metatarsal",169.99,"Piel","https://www.redwingshoes.com/worx/i-beam-05610.html"),
m("soldador","Red Wing","TruWelt 4489, 10 pulgadas con metatarsal",254.99,"Nobuck impermeable","https://www.redwingshoes.com/mens/work/waterproof/truwelt-04489.html"),
m("ingeniero","Timberland PRO","Pit Boss 6 pulgadas, casquillo de acero",144.95,"Piel",Z+"men/OgT0CY4QagECegLTBIIBAo8WwAEC4gIFGAcHDw0.zso",nota="Más de 1.100 reseñas en Zappos."),
m("ingeniero","Wolverine","Raider DuraShocks 6 pulgadas",174.95,"Piel",Z+"null/OgTyDq8JegTTBNgEggEDjBYD4gIEBwcPDw.zso"),
m("ingeniero","KEEN Utility","Cincinnati 6 pulgadas impermeable, casquillo de carbono",199.95,"Piel",Z+"null/OgTyDq8JegTTBNgEggEDjBYD4gIEBwcPDw.zso"),
m("ingeniero","CAT","Threshold impermeable, casquillo de acero",119.95,"Piel",Z+"shoes/CK_XAToC5Al6AtgEggEDmYAF4gIDAQcP.zso"),
m("hiking","Timberland PRO","Keele Ridge impermeable, casquillo de acero",109.95,"Piel",Z+"men/OgKrFmoBAnoE0wTYBIIBA5EWA8ABAuICBRgHDw8N.zso"),
m("hiking","KEEN Utility","Flint II impermeable, casquillo de acero",160,"Piel",Z+"null/OgTyDq8JegTTBNgEggEDjBYD4gIEBwcPDw.zso"),
m("operario","Wolverine","Floorhand, casquillo de acero",109.95,"Piel",Z+"null/OgTyDq8JegTTBNgEggEDjBYD4gIEBwcPDw.zso"),
m("operario","CAT","Striver, casquillo de acero",89.99,"Piel",Z+"men/OgT0CY4QagECegLTBIIBAo8WwAEC4gIFGAcHDw0.zso"),
m("tenis","Skechers Work","Cankton, casquillo de acero",54.99,"Piel y sintético","https://www.walmart.com/ip/Skechers-Work-Men-s-Cankton-Lace-Up-Athletic-Steel-Toe-Safety-Shoes-Wide-Available/117714753",nota="Más de 1.000 reseñas en Walmart."),
m("tenis","KEEN Utility","Sparta XT, casquillo de aluminio",110,"Sintético",Z+"keen-utility-tacoma-8-xt-csa"),
m("tenis","Timberland PRO","Setra Mid, casquillo de compuesto",110,"",Z+"null/OgaDFocWnA16AtMEggECmxbiAgQHBwcP.zso"),
m("capellada","KEEN Utility","Sparta II, casquillo de aleación",115,"Malla de ingeniería",Z+"keen-utility/OgLQEFoC7BZ6AtgEggEDmYAF4gIDCwcP.zso",nota="Confirmar que la capellada sea de una pieza."),
m("soldador-media","Ariat","WorkHog pull-on, casquillo de acero",214.95,"Piel","https://www.bootbarn.com/ariat-mens-workhog-11-steel-toe-work-boots/030314.html",nota="Bota wellington sin cordones."),
m("soldador-media","Wolverine","Floorhand Wellington 10 pulgadas, casquillo de acero",134.99,"Piel","https://www.dickssportinggoods.com/o/boots/slip-on-farm-boots"),
m("soldador-media","Thorogood","Wellington 10 pulgadas impermeable, casquillo de seguridad",160,"Piel","https://www.zappos.com/null/OgTUCqcVegLTBIIBAo4W4gIDBwcP.zso",nota="Precio de oferta."),
m("soldador-media","Justin","Taskmaker pull-on, casquillo de acero",149.95,"Piel","https://www.bootbarn.com/op/steel-toe-pull-on-boots"),
m("tenis","Reebok Work","Fusion Flexweave, casquillo de compuesto",124.95,"Tejido de una pieza","https://www.walmart.com/ip/352487218"),
m("tenis","Puma Safety","Celerity Knit, casquillo de acero (dama)",114.99,"Tejido","https://www.tractorsupply.com/tsc/product/puma-womens-celerity-knit-steal-toe-work-shoe-642915-1475404"),
m("agro","Georgia Boot","Farm and Ranch Lacer",184.99,"Piel, suela de caucho","https://www.dickssportinggoods.com/a/farm-and-ranch-work-boots-0rtz01a.html"),
m("agro","Georgia Boot","Farm N Ranch 6 pulgadas impermeable, casquillo de acero",124.99,"Piel","https://www.tractorsupply.com/tsc/product/georgia-boot-mens-6-in-brown-farm-n-ranch-steel-waterproof-lace-up-1286199"),
m("agro","Wolverine","Rancher Wellington impermeable, casquillo de acero",149.99,"Piel, suela de caucho","https://www.dickssportinggoods.com/o/family-farm-and-home-boots"),
m("pantanera","Honeywell (Servus)","Servus XTP 15 pulgadas, casquillo de acero",53.70,"PVC","https://www.walmart.com/ip/115385709"),
m("pantanera","Muck Boot","Chore, casquillo de acero",179.99,"Caucho","https://www.dickssportinggoods.com/o/dairy-farm-boots"),
m("blanca","Dunlop","81012 blanca, casquillo de acero",42.85,"PVC","https://www.fullsource.com/dunlop-81012"),
m("blanca","Dunlop","FoodPro Purofort MultiGrip",133.29,"Poliuretano","https://bunzlprocessor.com/dunlop-foodpro-purofort-multigrip-safety-steel-toe-boots")]

IT=[m("soldador","Cofra","Welder BIS S3 HRO",80.90,"Piel","https://www.ebay.de/itm/161880432016"),
m("soldador","Base Protection","Special Welder S3 HRO",76.30,"Piel","https://www.ebay.de/itm/193723678399"),
m("soldador","Sixton Peak","Weld S3 HRO HI",None,"Piel, suela Vibram","https://www.galaxus.it/en/s4/product/sixton-safety-welding-boots-weld-s3-hro-hi-gr38-s3-38-work-shoes-34756746"),
m("ingeniero","Cofra","Steal S3",72,"Nobuck hidrorrepelente","https://www.ebay.de/itm/143529868031"),
m("ingeniero","Diadora Utility","Glove II High S3 HRO",None,"Piel","https://www.manomano.it/cat/scarpe+antinfortunistiche+alte"),
m("operario","Cofra","Hata S3 CI",50.10,"","https://www.ebay.de/itm/193340202225"),
m("operario","Cofra","Monti S3",54.90,"","https://www.manomano.it/p/scarpe-antinfortunistica-upower-red-lion-summer-s1p-src-u-power-estive-tela-34400850?model_id=9063321",nota="292 reseñas en ManoMano."),
m("tenis","Diadora Utility","Glove MDS Low S3 HRO",89.99,"Piel","https://www.manomano.it/cat/stivali+ginocchio"),
m("tenis","U-Power","Active S1P",90.90,"","https://www.manomano.it/cat/stivali+ginocchio"),
m("tenis","Diadora Utility","Run Net Airbox Mid S3",153.99,"","https://www.manomano.it/cat/scarpe+antinfortunistiche+alte"),
m("capellada","U-Power","Red Lion Summer S1P",None,"Tela","https://www.manomano.it/p/scarpe-antinfortunistica-upower-red-lion-summer-s1p-src-u-power-estive-tela-34400850?model_id=9063321",nota="Confirmar que la capellada sea de una pieza."),
m("tenis","U-Power","Bran ESD S1PS",None,"Tejido U-Knit","https://www.ilprodottomigliore.it/u-power-o-diadora"),
m("tenis","Diadora Utility","Glove Text Low S1P",None,"Tejido y gamuza","https://it.rs-online.com/web/p/scarpe-sportive-antinfortunistiche/1892628"),
m("ingeniero","U-Power","Henry alta S3",127.73,"","https://www.manomano.it/cat/scarpe+antinfortunistiche+alte"),
m("ingeniero","Base Protection","K-Road Top S3 HRO",139.70,"","https://www.manomano.it/cat/scarpe+antinfortunistiche+alte"),
m("pantanera","Dunlop","Protomastor S5",31.03,"PVC","https://it.rs-online.com/web/c/dpi-e-abbigliamento-da-lavoro/scarpe/stivali-antinfortunistici/?pn=10",nota="Precio sin IVA."),
m("pantanera","Industrial Starter","Bota de PVC S5 amarilla",None,"PVC","https://www.yeppon.it/products/stivali-pvc-safety-giallo-991353"),
m("blanca","Dunlop","Purofort CA61131 S4 blanca",54.90,"Purofort","https://www.ebay.de/itm/153213604586"),
m("blanca","Bekina","Steplite Food S4",64.59,"Poliuretano","https://www.3tres3.com/it/guida333/aziende/333shop-en/bekina-steplite-food-s4-src-ci-boot-20_2961",nota="Precio sin IVA.")]
DE=[m("soldador","Elten","Carl II, bota de soldador S3 HI HRO",None,"Piel vacuna","https://www.galaxus.de/en/s4/product/elten-carl-ii-welding-boots-size-40-black-s3-fo-sc-lg-hi-hro-sr-en-iso-20345-cowhide-leather-s3-40-w-46790854"),
m("ingeniero","Elten","Maddox BOA Mid ESD S3",79.99,"","https://www.ebay.de/t/Uvex-1/109674/bn_7005511209"),
m("hiking","Haix","Black Eagle Safety 56 Mid",115,"","https://www.ebay.de/t/Uvex-1/109674/bn_7005511209",nota="Entre 115 y 139 euros en eBay."),
m("operario","uvex","2 6502.2 S3",80,"","https://www.ebay.de/t/U-Power-Stiefel/109674/bn_82898579"),
m("tenis","Elten","Maddox Low ESD S3",78.89,"","https://preisvergleich.check24.de/ul/arbeitsschuhe/4AG2053E7MG7J-uvex-unisex-arbeits-und-sicherheitsschuhe.html"),
m("tenis","uvex","1 G2 bajo S3",107.99,"Microvelours","https://www.preissuchmaschine.de/preisvergleich/uvex-1-g2-halbschuhe-500003814877.html"),
m("tenis","Puma Safety","Airtwist Black Low S3 ESD",117.71,"","https://www.ebay.de/t/Sicherheitsschuhe-S2/109674/bn_7005481207"),
m("tenis","Puma Safety","Elevate Knit Black Low S1P",74.90,"Tejido","https://preisvergleich.check24.de/ul/arbeitsschuhe/9AG105G0E00PM-uvex-unisex-arbeitsschuhe.html",nota="Más de 1.400 reseñas en Check24."),
m("tenis","Puma Safety","Blaze Knit Low S1P",99.86,"Tejido","https://www.kaufland.at/product/319922292/"),
m("tenis","Puma Safety","Xelerate Knit ESD",121.48,"Tejido","https://www.testbericht.de/produkte/puma-xelerate-knit"),
m("ingeniero","Elten","Renzo Mid ESD S3",None,"Piel vacuna","https://preisvergleich.check24.de/ul/sicherheitsschuhe/"),
m("operario","Elten","Renzo Low S3, zapato de obra",58.10,"","https://www.kaufland.de/product/315347001/"),
m("operario","Atlas","Anatomic Bau 500 S3",70.10,"Piel impermeable","https://www.kaufland.de/product/447272811/"),
m("pantanera","Dunlop","Protomastor S5",27.51,"PVC","https://www.kaufland.de/product/200251581/"),
m("pantanera","Bekina","StepliteX SolidGrip S5",85.50,"Poliuretano","https://www.kaufland.de/product/200251581/"),
m("blanca","Dunlop","FoodPro Purofort S4 blanca",57.75,"Purofort","https://www.kaufland.de/product/315347006/"),
m("blanca","Dunlop","Work-It PVC blanca S4",28.00,"PVC","https://www.kaufland.de/product/315347006/"),
m("blanca","Bekina","Steplite EasyGrip S4 blanca",68.08,"Poliuretano","https://www.kaufland.de/product/447274002/")]
UK=[m("soldador","Amblers Safety","AS303c con metatarsal",None,"","https://www.toolstation.com/workwear-safety/safety-footwear/c737?page=36"),
m("ingeniero","Amblers Safety","FS9, cosida Goodyear",44.99,"Piel","https://www.sportsdirect.com/amblers-safety-fs9-goodyear-welted-safety-boot-019930",nota="El modelo insignia de la marca según un distribuidor."),
m("ingeniero","Dr. Martens","Icon FS64",80.99,"Piel","https://its.co.uk/pd/FS64-Dr-Martens-ICON-Safety-Boots---Black-_DRMFS64.htm"),
m("hiking","Portwest","Steelite All Weather Hiker FW66 S3",58.79,"","https://wraybros.co.uk/collections/safety-hiker-boots"),
m("hiking","Amblers Safety","FS161 hiker",103.96,"","https://wraybros.co.uk/collections/safety-boots"),
m("operario","V12","Lynx impermeable",84.98,"","https://www.toolstation.com/workwear-safety/safety-footwear/c737?page=14"),
m("operario","Portwest","Protector Plus FW08 S1P",10.35,"","https://www.bestworkwear.co.uk/safety-footwear/mens-safety-boots-shoes/standard-safety-boots.html?___SID=U",nota="Precio de oferta."),
m("operario","Click","CDDS3CMS chukka bidensidad S3",9.95,"","https://www.bestworkwear.co.uk/safety-footwear/mens-safety-boots-shoes/standard-safety-boots.html?___SID=U",nota="Precio de oferta."),
m("tenis","V12","Agile, tenis de seguridad",59.98,"","https://www.toolstation.com/workwear-safety/safety-footwear/c737?page=27"),
m("pantanera","Portwest","Steelite Safety Wellington FW95 S5",88.20,"","https://wraybros.co.uk/collections/safety-boots"),
m("pantanera","Dunlop","Purofort Multigrip verde",49.92,"Purofort","https://www.glovesnstuff.com/dunlop-purofort-multigrip-green-food-industry-safety-wellingtons",nota="Para industria de alimentos."),
m("blanca","Dunlop","FoodPro Purofort Multigrip blanca S4",45.65,"Purofort","https://www.pricerunner.com/pl/734-3658485/Work-Clothes/Dunlop-Purofort-Foodpro-Multigrip-Compare-Prices",nota="El más bajo entre 11 tiendas; en otras llega a 77,99."),
m("blanca","Dunlop","Work-It blanca",39.99,"PVC","https://www.decathlon.co.uk/vc/dunlop-wellies"),
m("blanca","Dunlop","Protomastor blanca",37.99,"PVC","https://www.decathlon.co.uk/vc/dunlop-wellies"),
m("tenis","Portwest","Compositelite Wire Lace Knit FT08 S1P",32.99,"Tejido","https://www.workwearexpress.com/portwest-compositelite-wire-lace-safety-trainer-knit-s1p"),
m("tenis","Amblers Safety","AS714 Bolt S1P",49.99,"","https://www.screwfix.com/p/amblers-as714-bolt-size-12-black-steel-toe-cap-safety-trainers/266vw"),
m("agro","Buckler","Buckflex B1150, bota dealer de seguridad",89.80,"Piel, suela de caucho","https://bataltd.co.uk/clothing-footwear/footwear/workwear/c506"),
m("agro","Amblers Safety","FS165, bota dealer de seguridad",52.99,"Piel crazy horse","https://www.screwfix.com/p/amblers-fs165-size-5-brown-steel-toe-cap-safety-dealer-boots/351xt"),
m("pantanera","Amblers Safety","FS99 verde S5",None,"PVC y nitrilo","https://www.screwfix.com/p/amblers-fs99-size-6-5-green-steel-toe-cap-safety-wellies/153xh",nota="Hecha para agro e industria.")]
CORTO={"soldador":"Sold. cuero","soldador-micro":"Sold. microfibra","soldador-media":"Sold. caña media","ingeniero":"Ing. gerente","hiking":"Ing. hiking","operario":"Operario","tenis":"Tenis","capellada":"Bota 1 pieza","agro":"Agro","pantanera":"Pantanera","blanca":"Blanca"}
# 2 = visto en tienda o buscador; 1 = por confirmar
def cb(**k): return {a.replace("_","-"):v for a,v in k.items()}
COB={"co":{},
"mx":{"Truper":cb(blanca=2,pantanera=1,operario=1),"Bata Industrials":cb(blanca=2),"Guarsa":cb(blanca=2),"Caribú":cb(tenis=2,ingeniero=2),"Urrea":cb(operario=2),"Barretero":cb(ingeniero=1,operario=1),"Calzado Veneto":cb(ingeniero=1,operario=1),"Industrias Frick":cb(ingeniero=1,operario=1),"Tony":cb(operario=1),"Rhino":cb(operario=1,pantanera=1),"Armada":cb(operario=1),"Ferrato":cb(ingeniero=1),"Goodyear (licencia)":cb(operario=1,tenis=1),"RAM (licencia)":cb(operario=1)},
"us":{"Irish Setter (Red Wing)":cb(soldador=2),"Iron Age":cb(soldador=2),"CAT":cb(soldador=2,hiking=1,tenis=1),"Dr. Martens":cb(soldador_media=2),"Carhartt":cb(soldador_media=2,agro=2),"KEEN Utility":cb(soldador_media=2),"Ariat":cb(agro=2,ingeniero=1),"Bekina":cb(pantanera=2,blanca=2),"Tingley":cb(pantanera=2),"LaCrosse":cb(pantanera=2),"Dunlop":cb(pantanera=2),"Honeywell (Servus)":cb(blanca=2),"Skechers Work":cb(capellada=1),"Red Wing":cb(ingeniero=1),"Rocky Brands":cb(ingeniero=1)},
"it":{"U-Power":cb(soldador=2,ingeniero=2,hiking=1),"Giasco":cb(soldador=2,ingeniero=1),"Lewer":cb(ingeniero=2),"Cofra":cb(pantanera=1,blanca=1,tenis=1),"Nora":cb(blanca=2,pantanera=1),"Diadora Utility":cb(capellada=1),"Exena":cb(tenis=1),"Montebove":cb(hiking=1),"FTG":cb(operario=1,tenis=1),"Pezzol":cb(ingeniero=1),"Sir Safety System":cb(operario=1),"Industrial Starter":cb(operario=1),"Gabri":{},"Blue Tech Safety":{}},
"de":{"Steitz Secura":cb(soldador=2,ingeniero=1),"Atlas":cb(ingeniero=2,operario=2,tenis=1),"uvex":cb(blanca=2,pantanera=1),"Puma Safety":cb(ingeniero=1,capellada=1),"Haix":cb(tenis=1),"Elten":cb(operario=1),"Engelbert Strauss":cb(ingeniero=1,tenis=2),"Würth Modyf":cb(tenis=2),"Stabilus Safety":cb(operario=1),"Lupos":cb(operario=1),"Heinrich Klumpen Söhne":{}},
"uk":{"Rock Fall":cb(soldador=2,ingeniero=2,tenis=2),"Buckler":cb(pantanera=2),"Blackrock":cb(operario=2,agro=2),"Goliath":cb(soldador=2,soldador_media=2),"Portwest":cb(soldador=2,blanca=2,tenis=1),"Amblers Safety":cb(tenis=2),"Himalayan":cb(operario=2),"Magnum":cb(operario=2),"Apache":cb(operario=1,tenis=1),"JCB":cb(ingeniero=1),"Grafters":cb(operario=1),"Beeswift":cb(operario=1),"Result":cb(tenis=1),"Unbreakable":cb(operario=1)}}
DATA={"actualizado":"15 de diciembre de 2026","tipos":[{"id":a,"nombre":b,"corto":CORTO[a]} for a,b in T],
"paises":[{"id":"co","nombre":"Colombia","corto":"Colombia","moneda":"COP","tasa":3507.07,"precio":"Mayorista sin IVA","modelos":CO},
          {"id":"mx","nombre":"México","corto":"México","moneda":"MXN","tasa":19.759,"precio":"Internet con IVA","modelos":MX},
          {"id":"us","nombre":"Estados Unidos","corto":"EE. UU.","moneda":"USD","tasa":1,"precio":"Internet, sin impuesto de venta","modelos":US},
          {"id":"it","nombre":"Italia","corto":"Italia","moneda":"EUR","tasa":1/1.0865,"precio":"Internet","modelos":IT},
          {"id":"de","nombre":"Alemania","corto":"Alemania","moneda":"EUR","tasa":1/1.0865,"precio":"Internet","modelos":DE},
          {"id":"uk","nombre":"Reino Unido","corto":"Reino Unido","moneda":"GBP","tasa":1/1.2997,"precio":"Internet","modelos":UK}]}
TERM={"mx":{"soldador":"bota de soldador sin agujetas","soldador-micro":"bota de soldador sintética","soldador-media":"bota de soldador media caña (roper)","ingeniero":"bota industrial dieléctrica de piel","hiking":"bota tipo hiker con casquillo","operario":"borceguí de obra con casquillo","tenis":"tenis de seguridad con casquillo, tejido","capellada":"bota tejida con casquillo","agro":"bota de campo, suela de hule","pantanera":"bota de hule (PVC) con casquillo","blanca":"bota sanitaria blanca"},
"us":{"soldador":"welding boots, met guard","soldador-micro":"synthetic welding boots","soldador-media":"pull-on wellington work boots, steel toe","ingeniero":"6-inch leather work boots, safety toe","hiking":"safety toe hiker","operario":"steel toe construction work boots","tenis":"knit safety toe work sneakers","capellada":"knit mid work boots, safety toe","agro":"farm and ranch work boots","pantanera":"PVC knee boots, steel toe","blanca":"white food processing boots"},
"uk":{"soldador":"welders safety boots","soldador-micro":"microfibre welders boots","soldador-media":"mid-leg foundry boots, rigger boots","ingeniero":"leather safety boots S3","hiking":"safety hiker boots","operario":"site safety boots, chukka","tenis":"knit safety trainers","capellada":"knit safety boots","agro":"agricultural safety boots, dealer boots","pantanera":"safety wellingtons S5","blanca":"white food industry wellingtons S4"},
"it":{"soldador":"scarpe da saldatore S3 HRO","soldador-micro":"scarpa da saldatore in microfibra","soldador-media":"stivale da saldatore a mezza gamba","ingeniero":"scarpa antinfortunistica alta in pelle S3","hiking":"scarpa antinfortunistica da trekking","operario":"scarponcino da cantiere S3","tenis":"scarpa antinfortunistica in maglia","capellada":"scarpa antinfortunistica alta in tessuto","agro":"stivale da agricoltura in pelle","pantanera":"stivale di sicurezza in PVC S5","blanca":"stivale bianco alimentare S4"},
"de":{"soldador":"Schweißerstiefel S3 HRO","soldador-micro":"Schweißerschuh Mikrofaser","soldador-media":"Schweißerstiefel halbhoch, Gießerstiefel","ingeniero":"Sicherheitsstiefel Leder S3","hiking":"Sicherheitsschuh im Trekkingstil","operario":"Bausicherheitsstiefel S3","tenis":"Sicherheitssneaker Strick","capellada":"Sicherheitsstiefel Strick, knöchelhoch","agro":"Sicherheitsstiefel Landwirtschaft, Leder","pantanera":"PVC-Sicherheitsstiefel S5","blanca":"weiße Sicherheitsstiefel Lebensmittel S4"}}
for _p in DATA["paises"]:
    _p["marcas"]=COB[_p["id"]]; _p["terminos"]=TERM.get(_p["id"],{})
HTML=open("plantilla.html",encoding="utf-8").read()
def render(inline):
    d=json.loads(json.dumps(DATA))
    for p in d["paises"]:
        for x in p["modelos"]:
            if x["img"]: x["img"]=B64[x["img"]] if inline else f"imagenes/{x['img']}.jpg"
    js="window.MAPA = "+json.dumps(d,ensure_ascii=False,indent=1)+";\n"
    return js
open(ROOT+"/datos.js","w",encoding="utf-8").write(render(False))
open(ROOT+"/index.html","w",encoding="utf-8").write(HTML.replace("<!--DATOS-->",'<script src="datos.js"></script>'))
open("mapa-referentes-vista.html","w",encoding="utf-8").write(HTML.replace("<!--DATOS-->","<script>"+render(True)+"</script>"))
open(ROOT+"/README.md","w",encoding="utf-8").write("""# Guffo Seguridad · Mapa de referentes

Árbol para escoger los referentes por país: país → tipo de bota → marca → modelo.

## Cómo verlo

Abra `index.html` en el navegador. Si el repositorio está en GitHub, active GitHub Pages sobre la rama principal y queda publicado.

## Cómo se usa

1. Escoja el país.
2. Abra un tipo de bota y una marca.
3. Marque la casilla del modelo que queda como referente.
4. El panel **Estructura elegida** se arma solo, con precio local y en dólares.
5. Use **Copiar como Markdown** o **Descargar selección** para guardar el resultado.

La selección se guarda en el navegador de quien la hace. Para que quede para todos, descargue la selección y súbala al repositorio.

## Cómo agregar un país, una marca o un modelo

Todo está en `datos.js`. Cada modelo es una línea con `tipo`, `marca`, `modelo`, `precio`, `material`, `url`, `img`, `sel` y `nota`. Las fotos van en `imagenes/`.

```
guffo-mapa-referentes/
├── index.html
├── datos.js
├── imagenes/
└── README.md
```

Precios vistos el 14 de diciembre de 2026. Colombia: mayorista sin IVA. México: tienda en internet con IVA. No son comparables uno a uno todavía.
""")
print(len(CO),len(MX))
