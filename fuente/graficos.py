import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
INK="#1f2933"; MUTE="#7b8794"; ACC="#e8590c"; SOFT="#f1f3f5"; MID="#ced4da"
plt.rcParams["font.family"]="DejaVu Sans"

# 1 escalera de precios
fig,ax=plt.subplots(figsize=(11,4.6),dpi=160)
rows=[("Licencia internacional\n(Jeep, CAT, Timberland)",1550,2300,MID),
      ("Marca mexicana establecida\n(Van Vien, Riverline, Berrendo)",1100,1500,MID),
      ("Guffo hoy · tenis de confort",949,949,ACC),
      ("Genérica o importada sin marca",570,800,MID)]
for i,(lab,a,b,c) in enumerate(rows[::-1]):
    if a==b:
        ax.plot([a],[i],marker="o",ms=18,color=c,zorder=3)
        ax.text(a,i+0.38,"\\$949",ha="center",va="bottom",fontsize=13,color=ACC,fontweight="bold")
    else:
        ax.barh(i,b-a,left=a,height=0.5,color=c,zorder=2)
        ax.text(b+25,i,f"\\${a:,} a \\${b:,}".replace(",","."),va="center",fontsize=11,color=INK)
    ax.text(480,i,lab,ha="right",va="center",fontsize=11,color=INK)
ax.axvspan(949,1199,color=ACC,alpha=0.10,zorder=0)
ax.text(1074,3.62,"hueco propuesto\n\\$949 a \\$1.199",ha="center",va="center",fontsize=10,color=ACC)
ax.set_xlim(500,2650); ax.set_ylim(-0.6,4.0); ax.set_yticks([])
ax.set_xticks([600,1000,1400,1800,2200]); ax.set_xticklabels(["$600","$1.000","$1.400","$1.800","$2.200"],color=MUTE)
for s in ["top","right","left"]: ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(MID); ax.tick_params(axis="x",colors=MUTE,length=0)
ax.set_title("Escalera de precios en línea · bota de seguridad en México (MXN)",loc="left",fontsize=14,color=INK,fontweight="bold",pad=14)
fig.text(0.01,0.01,"Precios vistos en Mercado Libre México y Sears, diciembre de 2026. Muestra pequeña.",fontsize=9,color=MUTE)
plt.subplots_adjust(left=0.30,right=0.97,top=0.86,bottom=0.14)
fig.savefig("escalera-precios.png",facecolor="white"); plt.close()

# 2 la torta
fig,ax=plt.subplots(figsize=(11,5.4),dpi=160); ax.axis("off"); ax.set_xlim(0,12); ax.set_ylim(0,6)
ax.text(0,5.65,"La torta por tipo de trabajo · por dónde entrar",fontsize=14,color=INK,fontweight="bold")
tiles=[("Logística\ny almacén","Tenis de seguridad liviano",1),("Manufactura\nligera y maquila","Zapato liviano, antiestático",1),("Mantenimiento\ny electricistas","Borceguí dieléctrico",1),
       ("Soldadura y\nmetalmecánica","Bota sin agujetas, metatarsal",2),("Construcción","Borceguí con plantilla",2),("Servicios\ny vigilancia","Ocupacional antiderrapante",2),
       ("Petróleo, gas\ny minería","Bota alta impermeable",3),("Alimentos\ny agro","PVC o poliuretano",3)]
cols={1:(ACC,"white"),2:("#ffd8a8",INK),3:(SOFT,INK)}
pos=[(0,3.2),(4,3.2),(8,3.2),(0,1.5),(4,1.5),(8,1.5),(2,-0.2),(6,-0.2)]
for (t,s,p),(x,y) in zip(tiles,pos):
    bg,fg=cols[p]
    ax.add_patch(FancyBboxPatch((x+0.1,y+0.75),3.7,1.45,boxstyle="round,pad=0.02,rounding_size=0.15",fc=bg,ec="none"))
    ax.text(x+0.35,y+1.72,t,fontsize=12,color=fg,fontweight="bold",va="center",linespacing=1.1)
    ax.text(x+0.35,y+1.02,s,fontsize=9.5,color=fg,va="center")
for i,(p,l) in enumerate([(1,"Entrada: un solo producto Tipo II + III"),(2,"Segunda fase"),(3,"Más adelante")]):
    ax.add_patch(FancyBboxPatch((0.1+i*4.2,0.05),0.3,0.22,boxstyle="round,pad=0.01,rounding_size=0.05",fc=cols[p][0],ec=MID,lw=0.5))
    ax.text(0.55+i*4.2,0.16,l,fontsize=9.5,color=INK,va="center")
fig.savefig("torta-segmentos.png",facecolor="white",bbox_inches="tight",pad_inches=0.25); plt.close()

# 3 ruta
fig,ax=plt.subplots(figsize=(11,3.6),dpi=160); ax.axis("off"); ax.set_xlim(0,12); ax.set_ylim(0,4)
ax.text(0,3.7,"La ruta: de León a México y luego a Estados Unidos",fontsize=14,color=INK,fontweight="bold")
steps=[("1","Producto","Un color, una tecnología,\n3 o 4 modelos",SOFT,INK),("2","Maquila en León","Proveedor con NOM-113\ny capacidad ociosa",SOFT,INK),
       ("3","México","Pauta de Guffo, Mercado\nLibre y canal empresa",ACC,"white"),("4","Estados Unidos","ASTM F2413 y origen\nT-MEC validado",INK,"white")]
for i,(n,t,s,bg,fg) in enumerate(steps):
    x=0.1+i*3.0
    ax.add_patch(FancyBboxPatch((x,0.6),2.55,2.3,boxstyle="round,pad=0.02,rounding_size=0.15",fc=bg,ec="none"))
    ax.text(x+0.25,2.5,n,fontsize=20,color=fg,fontweight="bold",va="center",alpha=0.55)
    ax.text(x+0.25,1.85,t,fontsize=12.5,color=fg,fontweight="bold",va="center")
    ax.text(x+0.25,1.15,s,fontsize=9.5,color=fg,va="center",linespacing=1.3)
    if i<3: ax.add_patch(FancyArrowPatch((x+2.62,1.75),(x+2.98,1.75),arrowstyle="-|>",mutation_scale=16,color=MUTE,lw=1.5))
fig.savefig("ruta-leon-eeuu.png",facecolor="white",bbox_inches="tight",pad_inches=0.25); plt.close()
