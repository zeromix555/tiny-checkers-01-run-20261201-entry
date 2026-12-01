import json,os,http.client as h
u=os.environ["MAKEFUN_ENV_URL"][7:].split(":")
C=h.HTTPConnection(u[0],int(u[1]))
def po(p,b):
 C.request("POST",p,json.dumps(b))
 r=C.getresponse();d=r.read()
 if r.status>399:raise X
 return json.loads(d)
D=((1,-1),(1,1),(-1,-1),(-1,1))
Y=range(32)
R=[i//4 for i in Y]
F=[(i%4)*2+R[i]%2 for i in Y]
Q=lambda r,f:r*4+f//2 if 0<=r<8 and 0<=f<8 else -1
T,J=[[[Q(R[s]+k*a,F[s]+k*b) for a,b in D] for s in Y] for k in(1,2)]
P=[3*R[i]+4*(2<=F[i]<=5)+5*(i<4) for i in Y]
G=[-3*(abs(2*F[i]-7)+abs(2*R[i]-7))//2 for i in Y]
L=15000
N=0
TT={}
KH=[0]*32
O=lambda B:B[0]|B[1]|B[2]|B[3]
HI=[[0]*1024,[0]*1024]
X=Exception
K=lambda m:(-m[2],-len(m[1]))
def pa(p):
 t=p.split();b=[0]*4
 for i,ch in enumerate(t[0]):
  j="bBwW".find(ch)
  if j>=0:b[j]|=1<<i
 return tuple(b),0 if t[1]=="b" else 1,int(t[2])
def jc(B,sd,s,ph,cp,kc,o):
 k=(B[sd*2+1]>>s)&1
 ds=range(4) if k else range(2*sd,2*sd+2)
 oc=O(B);fo=B[(1-sd)*2]|B[(1-sd)*2+1];fk=B[(1-sd)*2+1]
 y=False
 for q in ds:
  m=T[s][q];l=J[s][q]
  if m>=0 and (fo>>m)&1 and l>=0 and not (oc>>l)&1:
   y=True
   NB=list(B)
   NB[(1-sd)*2]&=~(1<<m);NB[(1-sd)*2+1]&=~(1<<m)
   NB[sd*2]&=~(1<<s);NB[sd*2+1]&=~(1<<s)
   z=(not k) and (l>=28 if sd==0 else l<4)
   NB[sd*2+1 if k or z else sd*2]|=1<<l
   nk=kc+((fk>>m)&1)
   if z:o.append((ph+(l,),cp+(m,),nk))
   else:jc(tuple(NB),sd,l,ph+(l,),cp+(m,),nk,o)
 if not y and cp:o.append((ph,cp,kc))
def gn(B,sd):
 o=[];m=B[sd*2]|B[sd*2+1];n=m
 while n:
  x=n&-n;s=x.bit_length()-1;n^=x
  jc(B,sd,s,(s,),(),0,o)
 if o:return o
 oc=O(B);n=m
 while n:
  x=n&-n;s=x.bit_length()-1;n^=x
  k=(B[sd*2+1]>>s)&1
  ds=range(4) if k else range(2*sd,2*sd+2)
  for q in ds:
   l=T[s][q]
   if l>=0 and not (oc>>l)&1:o.append(((s,l),(),0))
 return o
def ap(B,sd,mv):
 ph,cp=mv[0],mv[1];f=ph[0];t=ph[-1]
 NB=list(B)
 for x in cp:NB[(1-sd)*2]&=~(1<<x);NB[(1-sd)*2+1]&=~(1<<x)
 k=(NB[sd*2+1]>>f)&1
 NB[sd*2]&=~(1<<f);NB[sd*2+1]&=~(1<<f)
 z=(t>=28) if sd==0 else (t<4)
 NB[sd*2+1 if k or z else sd*2]|=1<<t
 return tuple(NB)
def ev(B,sd):
 s=0
 for x,v,t,sg in zip(B,(100,175,100,175),(P,G,P,G),(1,1,-1,-1)):
  while x:
   y=x&-x;i=y.bit_length()-1;x^=y;s+=sg*(v+t[i if sg>0 else 31-i])
 return s if sd==0 else -s
def qs(B,sd,a,b,nc,pl,ms=None):
 global N
 N+=1
 if N>L:raise X
 if ms is None:ms=gn(B,sd)
 if not ms:return -9999+pl
 cp=[m for m in ms if m[1]]
 if not cp:return ev(B,sd)
 cp.sort(key=K)
 for m in cp:
  B2=ap(B,sd,m);n2=0 if m[1] else nc+1
  sc=0 if n2>=40 else -qs(B2,1-sd,-b,-a,n2,pl+1)
  if sc>a:a=sc
  if a>=b:break
 return a
def sr(B,sd,dp,a,b,nc,pl):
 global N
 N+=1
 if N>L:raise X
 ms=gn(B,sd)
 if not ms:return -9999+pl
 if dp<=0:return qs(B,sd,a,b,nc,pl,ms)
 k=(B,sd);e=TT.get(k);bm=e[3]if e else None
 if e and e[0]>=dp:
  if e[1]==0:return e[2]
  a,b=(max(a,e[2]),b)if e[1]==1 else(a,min(b,e[2]))
  if a>=b:return e[2]
 ao=a
 if ms[0][1]:ms.sort(key=K)
 else:
  z=KH[pl]
  ms.sort(key=lambda m:-(1000000*(m==z)+HI[sd][m[0][0]*32+m[0][-1]]))
 if bm:
  try:ms.remove(bm);ms.insert(0,bm)
  except ValueError:pass
 bs=-99999;bt=ms[0]
 for m in ms:
  B2=ap(B,sd,m);n2=0 if m[1] else nc+1
  sc=0 if n2>=40 else -sr(B2,1-sd,dp-1,-b,-a,n2,pl+1)
  if sc>bs:bs=sc;bt=m
  if sc>a:a=sc
  if a>=b:
   if not m[1]:
    if KH[pl]!=m:KH[pl]=m
    HI[sd][m[0][0]*32+m[0][-1]]+=dp*dp
   break
 fl=2 if bs<=ao else (1 if bs>=b else 0)
 TT[k]=(dp,fl,bs,bt)
 return bs
st=lambda m:"".join("abcdefgh"[x%4*2+x//4%2]+str(x//4+1) for x in m[0])
def ch(B,sd,nc):
 global N
 ms=gn(B,sd)
 if len(ms)==1:return st(ms[0])
 ms.sort(key=K)
 be=ms[0]
 for dp in range(1,13):
  N=0
  try:
   cu=None;cs=-99999;a=-99999
   for m in ms:
    B2=ap(B,sd,m);n2=0 if m[1] else nc+1
    sc=0 if n2>=40 else -sr(B2,1-sd,dp-1,-99999,-a,n2,1)
    if sc>cs:cs=sc;cu=m
    if sc>a:a=sc
   be=cu
   ms.remove(cu);ms.insert(0,cu)
  except X:break
 return st(be)
while(g:=po("/game",{}))["status"]!="done":
 TT.clear()
 while g["status"]=="your_move":
  B,sd,nc=pa(g["position"])
  mv=ch(B,sd,nc)
  lm=g["legal_moves"]
  if mv not in lm:mv=lm[0]
  try:g=po("/move",{"game":g["game"],"move":mv})
  except X:break
