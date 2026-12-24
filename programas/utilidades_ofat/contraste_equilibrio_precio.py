# 20261224: contraste de la seccion "Equilibrio entre el precio de la Seguridad y el rendimiento" de main.tex (pilotos 325 a 354)
# Prediccion sin ajustar nada: primera era k en que el precio b^k supera lo pagable P_k = (y_k*G/N - gasto)/(s + k*m*f)
import pandas as pd, glob, numpy as np, math
R="C:/Users/Usuario/Desktop/.venv2/resultados_simulacion/"
def lee(d,n): return pd.read_csv(glob.glob(d+f"/{n}_S*.csv")[0]).set_index("Tick")
E=math.e; F=1.618034
cfg={}
for a,(b,rf,y) in {325:(E,1,'T'),328:(E,1,'T'),331:(E,1,'b'),334:(F,1,'T'),337:(E,1,'T'),340:(E,1,'T'),343:(E,2,'T'),346:(E,.5,'T'),349:(E,2,'T'),352:(E,.5,'T')}.items():
    for i in range(3): cfg[a+i]=(b,rf,y)
def Pk(k,b,G,N,m,v,s,f,y): return (((k+1) if y=='T' else b**k)*G/N-m-v)/(s+k*m*f)
def kpred(b,G,N,m,v,s,f,y):
    for k in range(1,60):
        if b**k>Pk(k,b,G,N,m,v,s,f,y): return k
    return 60
tot=[]
for P,(b,rf,y) in cfg.items():
    obs={.1:[],.15:[],.2:[],.25:[],.3:[],.4:[],.5:[]};ca=[];pr=[];pr0=[];pr1=[];ult=[]
    for d in sorted(glob.glob(R+f"{P}_*/E1r*")):
        p=lee(d,"pib_per_capita");m_=lee(d,"mercado_eras_diario");c=lee(d,"capacidad_carga");q=lee(d,"diagnostico_cosecha")
        x=pd.DataFrame(dict(era=m_.Era_global,N=p.Vivos,seg=p.Seguridad_dia)); g=x.groupby("era").agg(n=("N","size"),N=("N","mean"),S=("seg","sum"),V=("N","sum")); g["seg"]=g.S/g.V
        y0=c[c.index<=365]; met=(y0.Energia_metabolismo_dia/y0.N).mean(); mov=(y0.Energia_movimiento_dia/y0.N).mean(); f=q[q.index<=365].Ren_extracciones_por_agente_dia.mean()
        for u in obs:
            o=None
            for k in g.index:
                if k>=1 and g.n[k]>=60 and g.seg[k]<u*(.8*met+k*met*f): o=k;break
            obs[u].append(o if o is not None else 99)
        _g=g[g.n>=60].seg; ca.append(int((_g/_g.shift()).iloc[1:].idxmin()))
        pr0.append(kpred(b,90*rf,100,.16,.14,.128,.2,y))
        # con la poblacion medida en cada era
        kk=60
        for k in range(1,60):
            N=g.N[k] if k in g.index else g.N.iloc[-1]
            if b**k>Pk(k,b,90*rf,N,met,mov,.8*met,f,y): kk=k;break
        pr1.append(kk)
    for a,bb,c,*o in zip(pr0,pr1,ca,*obs.values()): tot.append((P,a,bb,c,*o))
T=pd.DataFrame(tot,columns=["P","p0","p1","caida"]+["u%g"%u for u in obs]); T["g"]=np.where(T.P.between(331,333),"rinde=precio","T lineal")
for n,g in T.groupby("g"):
    for o in T.columns[3:-1]:
        for c in("p0","p1"): print(n,o,c,"exactas",(g[c]==g[o]).sum(),"a 1 era",((g[c]-g[o]).abs()<=1).sum(),"de",len(g),"sesgo",round((g[c]-g[o]).mean(),2))
print(T.groupby("P")[["p0","p1","caida","u0.25"]].agg(list).to_string())
