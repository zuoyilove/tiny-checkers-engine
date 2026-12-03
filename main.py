import json as j,os,urllib.request as w # v8b
U=os.getenv("MAKEFUN_ENV_URL")or exit()
F8=0x7f7f7f7f7f7f7f7f;F1=0xfefefefefefefefe
ST=[None]*64;V=[0,0,2,4,7,11,16,0];P=[0]*64
for s in range(64):
 r,f=divmod(s,8)
 ST[s]=[s+u*8+v if 0<=r+u<8 and 0<=f+v<8 else-1 for(u,v)in((1,-1),(1,1),(-1,1),(-1,-1))]
 P[s]=V[r]+(3 if 1<r<6 and 1<f<6 else 0)+(4+4*(f in(2,6))if r==0 else 0)
P2=P[::-1]
M=100000;TT={};N=[0];L=[0];F=[0]
def it(B,W,K):
 m=p=0
 for bb,sg in(B,1),(W,-1):
  while bb:
   l=bb&-bb;i=l.bit_length()-1;bb^=l
   m+=sg*(150 if K>>i&1 else 100);p+=sg*P[i if sg>0 else 63-i]
 return m,p
def df(B,W,K,sd,s,c,a,R,kg,tm):
 th=B if sd else W;em=~(B|W);ay=0;u=1<<s
 for d in(0,1,2,3)if kg else(2,3)if sd else(0,1):
  x=ST[s][d];z=ST[x][d]if x>=0 else-1
  if z<0 or not(em>>z&th>>x)&1:continue
  ay=1;nk=kg or(z<8 if sd else z>=56);v=1<<z;t=1<<x
  B2,W2=(B^u|v,W&~t)if sd==0 else(B&~t,W^u|v)
  K2=K&~t
  if kg:K2^=u|v
  elif nk:K2|=v
  c2=c|t;a.append(z)
  if nk and not kg:R.append(((1<<30)if tm and(a[0],z,c2)==tm else(1<<28)+c2.bit_count()*16,a[0],z,c2,tuple(a)))
  else:df(B2,W2,K2,sd,z,c2,a,R,nk,tm)
  a.pop()
 if not ay and c:R.append(((1<<30)if tm and(a[0],s,c)==tm else(1<<28)+c.bit_count()*16,a[0],s,c,tuple(a)))
def ca(B,W,K,sd,tm=None):
 R=[];p=W if sd else B
 while p:
  l=p&-p;s=l.bit_length()-1;p^=l;df(B,W,K,sd,s,0,[s],R,(K>>s)&1,tm)
 return R
def qi(B,W,K,sd,tm=None):
 em=~(B|W);us=W if sd else B;mn=us&~K;kg=us&K;R=[];T=P2 if sd else P
 for pc,ds in(mn,(-7,-9)if sd else(7,9)),(kg,(7,9,-7,-9)):
  for sh in ds:
   t=((pc<<sh)if sh>0 else(pc>>-sh))&(F8 if sh&7==7 else F1)&em
   while t:
    l=t&-t;i=l.bit_length()-1;f=i-sh;t^=l
    k=1<<30 if tm and(f,i)==tm[:2]else 1<<26 if pc is mn and(i<8 if sd else i>=56)else T[i]-T[f]
    R.append((k,f,i,0))
 return R
def mk(st,sd,f,t,c):
 B,W,K,m,p,q=st;bf=1<<f;bt=1<<t;wk=K>>f&1;cr=not wk and(t<8 if sd else t>=56);sg=-1 if sd else 1;T=P2 if sd else P
 p+=sg*(T[t]-T[f])
 if cr:m+=sg*50
 B2,W2=(B^bf|bt,W&~c)if sd==0 else(B&~c,W^bf|bt)
 cc=c
 while cc:
  l=cc&-cc;s=l.bit_length()-1;cc^=l
  m+=sg*(150 if K>>s&1 else 100);p+=sg*P[s if sg<0 else 63-s]
 K2=K&~c
 if wk:K2^=bf|bt
 elif cr:K2|=bt
 return B2,W2,K2,m,p,0 if c else q+1
def sr(st,sd,d,a,b):
 N[0]+=1
 if L[0]and N[0]>=L[0]:F[0]=1;return 0
 B,W,K,m,p,q=st
 if q>=40:return 0
 k=(B,W,K,sd,q);e=TT.get(k);tm=e[3]if e else None
 if e and e[0]>=d and(e[2]==0 or e[2]==1 and e[1]>=b or e[2]==2 and e[1]<=a):return e[1]
 cp=ca(B,W,K,sd,tm)
 if d<=0 and not cp:
  if not qi(B,W,K,sd):return-M
  return-m-p if sd else m+p
 mv=cp if cp else qi(B,W,K,sd,tm)
 if not mv:return-M
 mv.sort(reverse=True)
 a0=a;bs=-M-1;bm=mv[0]
 for i,v in enumerate(mv):
  st2=mk(st,sd,v[1],v[2],v[3])
  if i==0:s=-sr(st2,sd^1,d-1,-b,-a)
  else:
   s=-sr(st2,sd^1,d-1,-a-1,-a)
   if a<s<b:s=-sr(st2,sd^1,d-1,-b,-a)
  if F[0]:return 0
  if s>bs:bs=s;bm=v
  if s>a:a=s
  if a>=b:break
 TT[k]=(d,bs,(bs>=b)+2*(bs<=a0),bm[1:4])
 return bs
def ps(z):
 w=z.split();B=W=K=0
 for i,c in enumerate(w[0]):
  if c!='.':
   b=1<<((i//4)*8+(i%4)*2+(i//4)%2);B|=b*(c in'bB');W|=b*(c in'wW');K|=b*c.isupper()
 return B,W,K,w[1]!='b',int(w[2])
def ch(g):
 B,W,K,sd,q=ps(g["position"]);lg=g["legal_moves"]
 cp=ca(B,W,K,sd)
 mv=cp if cp else[(k,f,t,0,(f,t))for k,f,t,c in qi(B,W,K,sd)]
 def tx(v):return"".join(chr(97+(i&7))+str(i//8+1)for i in v[4])
 if not mv:return lg[0]
 m,p=it(B,W,K);st=(B,W,K,m,p,q);np=(B|W).bit_count()
 BD=(22000,14000,9000,6000)[(np>6)+(np>10)+(np>16)]
 if len(TT)>2e5:TT.clear()
 od=sorted(mv,reverse=True);N[0]=0;F[0]=0
 for d in range(1,65):
  L[0]=0 if d==1 else BD;a=-M-1;cb=None
  for v in od:
   s=-sr(mk(st,sd,v[1],v[2],v[3]),sd^1,d-1,-M-1,-a)
   if F[0]:break
   if s>a:a=s;cb=v
  if F[0]or not cb:break
  bs=cb;od.remove(cb);od.insert(0,cb)
 t=tx(bs)
 return t if t in lg else lg[0]
def po(p,b):
 try:
  with w.urlopen(w.Request(U+p,j.dumps(b).encode()))as r:return j.load(r)
 except:return{"_err":1}
while True:
 g=po("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  r=po("/move",{"game":g["game"],"move":ch(g)})
  g=po("/game",{})if"_err"in r else r
