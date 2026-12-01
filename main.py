import json as j,os,urllib.request as w
U=os.getenv("MAKEFUN_ENV_URL")or exit()
F8=0x7f7f7f7f7f7f7f7f;F1=0xfefefefefefefefe
ST=[None]*64;V=[0,0,2,4,7,11,16,0];P=[0]*64
for s in range(64):
 r,f=divmod(s,8)
 ST[s]=[(r+u)*8+f+v if 0<=r+u<8 and 0<=f+v<8 else-1 for(u,v)in((1,-1),(1,1),(-1,1),(-1,-1))]
 v=V[r]+(3 if 1<r<6 and 1<f<6 else 0)+(4+4*(f in(2,6))if r==0 else 0)
 P[s]=v
P2=P[::-1]
M=100000;KV=150;TT={};N=[0];L=[0];F=[0];BD=[0];KI=[-1]*512
def it(B,W,K):
 m=p=0
 for bb,sg in(B,1),(W,-1):
  while bb:
   l=bb&-bb;i=l.bit_length()-1;bb^=l
   m+=sg*(KV if K>>i&1 else 100);p+=sg*P[i if sg>0 else 63-i]
 return m,p
def df(B,W,K,sd,s,c,pa,R,kg):
 th=B if sd else W;em=~(B|W);n0=len(R);u=1<<s
 for d in(0,1,2,3)if kg else(2,3)if sd else(0,1):
  x=ST[s][d];z=ST[x][d]if x>=0 else-1
  if z<0 or not(em>>z&th>>x)&1:continue
  nk=kg or(z<8 if sd else z>=56);v=1<<z;t=1<<x
  if sd==0:B2=B^u|v;W2=W&~t
  else:W2=W^u|v;B2=B&~t
  K2=K&~t
  if kg:K2^=u|v
  elif nk:K2|=v
  c2=c|t;pa.append(z)
  if nk and not kg:R.append(((1<<28)+c2.bit_count()*16+8,pa[0],z,c2,tuple(pa)))
  else:df(B2,W2,K2,sd,z,c2,pa,R,nk)
  pa.pop()
 if len(R)==n0 and c:R.append(((1<<28)+c.bit_count()*16,pa[0],s,c,tuple(pa)))
def ca(B,W,K,sd):
 R=[];p=W if sd else B
 while p:
  l=p&-p;s=l.bit_length()-1;p^=l;df(B,W,K,sd,s,0,[s],R,(K>>s)&1)
 return R
def qi(B,W,K,sd,pl=0):
 em=~(B|W);us=W if sd else B;mn=us&~K;kg=us&K;R=[];T=P2 if sd else P
 for pc,ds in(mn,(-7,-9)if sd else(7,9)),(kg,(7,9,-7,-9)):
  for sh in ds:
   t=((pc<<sh)if sh>0 else(pc>>-sh))&(F8 if sh&7==7 else F1)&em
   while t:
    l=t&-t;i=l.bit_length()-1;f=i-sh;t^=l
    k=1<<26 if pc is mn and(i<8 if sd else i>=56)else 1<<24 if f*64+i==KI[pl]else T[i]-T[f]
    R.append((k,f,i,0))
 return R
def mk(B,W,K,sd,m,p,f,t,c,q):
 bf=1<<f;bt=1<<t;wk=K>>f&1;cr=not wk and(t<8 if sd else t>=56)
 sg=-1 if sd else 1;T=P2 if sd else P
 p+=sg*(T[t]-T[f])
 if cr:m+=sg*(KV-100)
 if sd==0:B2=B^bf|bt;W2=W&~c
 else:W2=W^bf|bt;B2=B&~c
 cc=c
 while cc:
  l=cc&-cc;s=l.bit_length()-1;cc^=l
  m+=sg*(KV if K>>s&1 else 100);p+=sg*P[s if sg<0 else 63-s]
 K2=K&~c
 if wk:K2^=bf|bt
 elif cr:K2|=bt
 return B2,W2,K2,m,p,0 if c else q+1
def sr(B,W,K,sd,m,p,d,a,b,pl,q):
 N[0]+=1
 if L[0]and N[0]>=L[0]:F[0]=1;return 0
 if q>=40:return 0
 k=(B,W,K,sd,q);e=TT.get(k)
 if e and e[0]>=d and(e[2]==0 or e[2]==1 and e[1]>=b or e[2]==2 and e[1]<=a):return e[1]
 cp=ca(B,W,K,sd)
 if d<=0 and not cp:
  if not qi(B,W,K,sd):return-M+pl
  return-m-p if sd else m+p
 mv=cp if cp else qi(B,W,K,sd,pl)
 if not mv:return-M+pl
 mv.sort(key=lambda x:-x[0])
 bs=-M;a0=a
 for v in mv:
  B2,W2,K2,m2,p2,q2=mk(B,W,K,sd,m,p,v[1],v[2],v[3],q)
  s=-sr(B2,W2,K2,sd^1,m2,p2,d-1,-b,-a,pl+1,q2)
  if F[0]:return 0
  if s>bs:bs=s
  if s>a:a=s
  if a>=b:
   if not v[3]:KI[pl]=v[1]*64+v[2]
   break
 TT[k]=(d,bs,(bs>=b)+2*(bs<=a0))
 return bs
def ps(z):
 w=z.split();B=W=K=0
 for i,c in enumerate(w[0]):
  if c!='.':
   b=1<<((i//4)*8+(i%4)*2+(i//4)%2)
   B|=b*(c in'bB');W|=b*(c in'wW');K|=b*c.isupper()
 return B,W,K,w[1]!='b',int(w[2])
def ch(g):
 B,W,K,sd,q=ps(g["position"]);lg=g["legal_moves"]
 if len(lg)==1:return lg[0]
 cp=ca(B,W,K,sd)
 mv=cp if cp else[(k,f,t,0,(f,t))for k,f,t,c in qi(B,W,K,sd)]
 def tx(v):return"".join("abcdefgh"[i&7]+str(i//8+1)for i in v[4])
 if not mv:return lg[0]
 m0,p0=it(B,W,K);np=(B|W).bit_count()
 BD[0]=(22000,14000,9000,6000)[(np>6)+(np>10)+(np>16)]
 if len(TT)>2e5:TT.clear()
 od=sorted(mv,key=lambda x:-x[0]);N[0]=0;F[0]=0
 for d in range(1,65):
  L[0]=0 if d==1 else BD[0];a=-M-1;cb=None
  for v in od:
   B2,W2,K2,m2,p2,q2=mk(B,W,K,sd,m0,p0,v[1],v[2],v[3],q)
   s=-sr(B2,W2,K2,sd^1,m2,p2,d-1,-M-1,-a,1,q2)
   if F[0]:break
   if s>a:a=s;cb=v
  if F[0]or not cb:break
  bs=cb;od.remove(cb);od.insert(0,cb)
 t=tx(bs)
 return t if t in lg else lg[0]
def po(pt,bo):
 try:
  with w.urlopen(w.Request(U+pt,data=j.dumps(bo).encode()))as r:return j.load(r)
 except Exception:return{"_err":1}
while True:
 g=po("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  r=po("/move",{"game":g["game"],"move":ch(g)})
  g=po("/game",{})if"_err"in r else r
