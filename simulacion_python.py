import numpy as np, json
H=3600.0; DT=0.25
raw=[(0,0.50),(1,0.42),(2,0.38),(3,0.38),(4,0.45),(5,0.70),(6,1.30),(7,1.85),(8,1.80),(9,1.45),(10,1.20),(11,1.10),(12,1.15),(13,1.30),(14,1.25),(15,1.00),(16,0.92),(17,0.92),(18,1.00),(19,1.25),(20,1.35),(21,1.25),(22,0.95),(23,0.65),(24,0.50)]
xs=np.array([p[0] for p in raw],float); ys=np.array([p[1] for p in raw],float)
tt=np.arange(0,24,DT)
m=np.interp(tt,xs,ys).mean()
ys=np.round(ys/m,3)
# ajuste fino: media exacta ~1
for _ in range(20):
    m=np.interp(tt,xs,ys).mean()
    if abs(m-1)<2e-4: break
    ys=np.round(ys/m,3)
print("media perfil",np.interp(tt,xs,ys).mean())
TABLE=list(zip(xs.astype(int).tolist(),ys.tolist()))
def f(t): return float(np.interp(t%24,xs,ys))
def run(apor=0.5,turb=4.0,dem=4.0,inc=0.0,pin0=50.0,atz0=60.0):
    A=425e6*atz0/100; P=120000*pin0/100; rows=[]
    n=int(round(48/DT))
    for k in range(n+1):
        t=k*DT
        demanda=dem*(1+inc/100)*f(t)*H
        consigna=turb*H
        T=max(0.0,min(consigna,demanda+(120000-P)/DT))
        D=min(demanda,P/DT+T)
        rows.append(dict(t=t,A=A,P=P,T=T,D=D,dem=demanda,nodem=demanda-D,apor=apor*H))
        A+= (apor*H-T)*DT; P+=(T-D)*DT
    return rows
SC={'S0 Base':{},
    'S1 Dia de mayor demanda (+15 %)':dict(inc=15),
    'S2 Dia de mayor demanda y ETAP reforzada a 4,6 m3/s':dict(inc=15,turb=4.6),
    'S3 ETAP reducida a 3 m3/s (mantenimiento)':dict(turb=3.0),
    'S4 Pinar inicial al 100 %':dict(pin0=100.0)}
out={}
for k,v in SC.items():
    r=run(**v); out[k]=r
    P=[x['P'] for x in r]
    nod=sum(x['nodem'] for x in r[:-1])*DT
    P24=[x['P'] for x in r if x['t']<=24.0001]; print('  dia1 fin',round(P24[-1]),' dia2 fin',round(P[-1]),' min dia1',round(min(P24)),' min dia2',round(min(P)), ' nodem d1',round(sum(x['nodem'] for x in r if x['t']<24)*DT),' nodem d2',round(sum(x['nodem'] for x in r if 24<=x['t']<48)*DT))
    print(f"{k}: Pinar ini {P[0]:.0f} fin {P[-1]:.0f} min {min(P):.0f} (t={r[int(np.argmin(P))]['t']:.2f}h) max {max(P):.0f} (t={r[int(np.argmax(P))]['t']:.2f}h) | Atazar fin {r[-1]['A']/1e6:.4f} hm3 ({r[-1]['A']/425e6*100:.3f}%) | no atendida {nod:,.0f} m3")
json.dump(dict(table=TABLE,out=out),open('sim24.json','w'))
print(TABLE)
