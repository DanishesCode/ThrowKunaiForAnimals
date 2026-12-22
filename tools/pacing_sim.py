# How long each unlock takes for a simulated player. Numbers are copied by hand from Shared/Config; run after changing prices.
import math,random,statistics as st,sys
R=["Farm","Forest","Savanna","Jungle","Desert","Snow","Swamp","Ocean","Volcano","Spooky","Sakura","Alien"]
bmin=[0,250,1500,5e3,15e3,60e3,250e3,1e6,10e6,100e6,1e9,50e9,1e12]
C,U,Ra,Ep,Le,My,Di,Et,Co=100,45,18,7,2.5,1,.3,.1,.03
A=[ [(3,C),(4,C),(4,C),(6,U),(7,U),(8,U),(14,Ra),(17,Ra)],
 [(11,C),(13,C),(22,U),(26,U),(50,Ra),(60,Ra),(100,Ep),(120,Ep)],
 [(39,C),(78,U),(94,U),(110,U),(180,Ra),(220,Ra),(360,Ep),(440,Ep)],
 [(300,U),(360,U),(420,U),(700,Ra),(840,Ra),(1400,Ep),(1700,Ep),(2800,Le)],
 [(1200,U),(1400,U),(2800,Ra),(3400,Ra),(5600,Ep),(6700,Ep),(11e3,Le),(13e3,Le)],
 [(13e3,Ra),(15e3,Ra),(18e3,Ra),(25e3,Ep),(30e3,Ep),(50e3,Le),(60e3,Le),(100e3,My)],
 [(63e3,Ra),(76e3,Ra),(130e3,Ep),(150e3,Ep),(250e3,Le),(300e3,Le),(520e3,My),(620e3,My)],
 [(360e3,Ra),(440e3,Ra),(730e3,Ep),(870e3,Ep),(1.5e6,Le),(1.7e6,Le),(3e6,My),(3.6e6,My)],
 [(4.8e6,Ep),(5.7e6,Ep),(9.5e6,Le),(11e6,Le),(20e6,My),(23e6,My),(41e6,Di),(49e6,Di)],
 [(34e6,Ep),(40e6,Ep),(67e6,Le),(81e6,Le),(140e6,My),(170e6,My),(290e6,Di),(350e6,Di)],
 [(250e6,Ep),(500e6,Le),(600e6,Le),(1e9,My),(1.2e9,My),(2.2e9,Di),(4.5e9,Et),(5.4e9,Et)],
 [(8e9,My),(9.7e9,My),(17e9,Di),(20e9,Di),(35e9,Et),(42e9,Et),(70e9,Co),(84e9,Co)] ]
sizes=[1,1.5,2.25,3.4,5,7.5,11,17]; sw=[1,.7,.25,.045,.004,.00018,4e-6,4.5e-8]
muts=[1,1.5,2,2.5,3,5,10,20]; mw=[1,.10,.04,.015,.006,.002,.0005,.00005]
faces={"N":range(1,7),"G":range(5,11),"R":range(11,21),"V":range(21,31),"X":range(31,41)} # X = Glitch
KP=[("Rusty","N",0),("Bamboo","G",500),("Iron","GN",1000),("Leaf","RN",50e3),("Fang","RG",1e6),("Viper","VR",35e6),("Frost","VRN",1.2e9),("Tidal","VRG",13e9),("Storm","XVV",250e9),("Hex","VVRR",2.5e12),("Overdrive","XXVV",45e12),("Magma","XVVVR",550e12),("Dragonbone","XXXXX",1.2e15)]
DP=[(3,0),(6,7.5e3),(12,90e3),(30,1.2e6),(60,18e6),(200,550e6),(1400,50e9),(15e3,650e9),(150e3,30e12),(5e6,400e12)]
EP=[(8,0),(10,500e3),(12,250e6),(14,95e9),(16,25e12),(18,300e12),(20,900e12)]
def sim(seed,K=KP,D=DP,E=EP,bm=bmin,An=A,maxmin=9000,train=.5,throwgap=19,rate=1.9,rebirth=False,hit=.85):
    rnd=random.Random(seed)
    t=25.;rng=50.;cash=0.;k=d=e=0;rank=0
    inc=[];times={};log=[];b=1;clock=throwgap;first=True;gift=False
    dt=5.
    while t<maxmin*60 and b<12:
        t+=dt; mult=1+.5*rank
        cash+=sum(inc)*dt*mult
        if inc: rng+=D[d][0]*rate*train*dt*mult
        clock+=dt*((1-train) if inc else 1)*.85
        def add(v):
            nonlocal cash
            if len(inc)<E[e][0]+rank: inc.append(v)
            else:
                m=min(inc)
                if v>m: inc.remove(m);inc.append(v);cash+=m*30
                else: cash+=v*30
        if not gift and t>=180:
            gift=True; add(110); log.append((t/60,"gift: epic animal"))
        while clock>=throwgap:
            clock-=throwgap
            if not first and rnd.random()>hit: continue
            i=max(j for j in range(12) if rng>=bm[j])
            f=math.log((rng+1)/(bm[i]+1))/math.log((bm[i+1]+1)/(bm[i]+1))
            c=[]
            for j,n in ((i,int(14*f+.5)),(i-1,14)):
                if j>=0 and n>0: c+=rnd.choices(An[j],[a[1] for a in An[j]],k=n)
            if not c: c=rnd.choices(An[0],[a[1] for a in An[0]],k=3)
            a=max(c,key=lambda a:a[0])
            L=sum(math.log10(rnd.choice(faces[x])) for x in K[k][1]); s=10**(.12*L)
            z=rnd.choices(sizes,[w*s**n for n,w in enumerate(sw)])[0]
            if first: z=max(z,1.5); log.append((t/60,"first catch"))
            first=False
            add(a[0]*z*rnd.choices(muts,[w*s**(n/3) for n,w in enumerate(mw)])[0])
        while True:
            o=[]
            if k+1<len(K): o.append((K[k+1][2],"k"))
            if d+1<len(D): o.append((D[d+1][1],"d"))
            if e+1<len(E): o.append((E[e+1][1],"e"))
            if not o: break
            p,w=min(o)
            if cash<p: break
            cash-=p
            if w=="k": k+=1; log.append((t/60,"kunai "+K[k][0]))
            if w=="d": d+=1; log.append((t/60,"dummy%d"%(d+1)))
            if w=="e": e+=1; log.append((t/60,"slots%d"%E[e][0]))
        if rebirth and cash>=5e6*50**rank and b>=2:
            cash=0;rng=50.;rank+=1;log.append((t/60,"REBIRTH%d"%rank))
        while b<12 and rng>=bm[b]:
            times[b]=t/60; log.append((t/60,"=="+R[b])); b+=1
    return times,log
def med(n=9,**kw):
    ev={}
    for s in range(n):
        for tm,e in sim(s,**kw)[1]: ev.setdefault(e,[]).append(tm)
    return sorted((st.median(v+[9e9]*(n-len(v))),e) for e,v in ev.items())
def show(**kw):
    m=[x for x in med(**kw) if x[0]<9e8]; p=0
    for tm,e in m: print("%8.1f min  +%6.1f  %s"%(tm,tm-p,e)); p=tm
if __name__=="__main__":
    print("NO REBIRTH"); show()
    print("WITH REBIRTH"); show(rebirth=True)
