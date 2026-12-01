import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F=[];R=[];NB=[];JP=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;F.append(f);R.append(r)
 n=[];j=[]
 for df,dr in ((-1,-1),(-1,1),(1,-1),(1,1)):
  a=f+df;b=r+dr
  n.append(b*4+(a-b%2)//2 if 0<=a<8 and 0<=b<8 else -1)
  c=f+2*df;d=r+2*dr
  j.append((b*4+(a-b%2)//2 if 0<=a<8 and 0<=b<8 else -1,d*4+(c-d%2)//2 if 0<=c<8 and 0<=d<8 else -1))
 NB.append(n);JP.append(j)
def ds(p): return (1,3) if p==1 else (0,2) if p==-1 else (0,1,2,3)
def cap(b,s,p,pa,tk,out):
 m=False
 for d in ds(b[p]):
  q,l=JP[p][d]
  if l>=0 and not b[l] and b[q]*s<0:
   v=b[q];c=b[p];b[p]=0;b[q]=0;b[l]=c
   if (c==1 and R[l]==7) or (c==-1 and R[l]==0):
    b[l]=c*2;out.append((tuple(pa+[l]),tuple(tk+[q])))
   else: cap(b,s,l,pa+[l],tk+[q],out)
   b[l]=0;b[p]=c;b[q]=v;m=True
 if not m and len(pa)>1: out.append((tuple(pa),tuple(tk)))
def gen(b,s,co=False):
 o=[]
 for i,p in enumerate(b):
  if p*s>0: cap(b,s,i,[i],[],o)
 if o or co: return o
 for i,p in enumerate(b):
  if p*s>0:
   for d in ds(p):
    j=NB[i][d]
    if j>=0 and not b[j]: o.append(((i,j),()))
 return o
def app(b,m):
 b=b[:];p=b[m[0][0]];b[m[0][0]]=0
 for t in m[1]: b[t]=0
 e=m[0][-1];b[e]=p*2 if (p==1 and R[e]==7) or (p==-1 and R[e]==0) else p
 return b
def ev(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   v=135 if p*p==4 else 100
   if p*p==1: v+=6*(R[i] if p>0 else 7-R[i])
   if 2<=F[i]<=5: v+=3
   if 3<=R[i]<=4: v+=2
   t+=v if p>0 else -v
 return t*s+3
TT={};N=[0];LIM=20000
class A(Exception): pass
def qs(b,s,a,be,q):
 N[0]+=1
 if N[0]>LIM: raise A
 v=ev(b,s)
 if v>=be: return v
 if v>a: a=v
 if q<=0: return a
 for m in gen(b,s,1):
  v=-qs(app(b,m),-s,-be,-a,q-1)
  if v>a: a=v
  if a>=be: return a
 return a
def sr(b,s,d,a,be,pl):
 N[0]+=1
 if N[0]>LIM: raise A
 k=(bytes([x+2 for x in b]),s);e=TT.get(k)
 if e and e[0]>=d:
  if e[1]==0: return e[2]
  if e[1]==1 and e[2]>=be: return e[2]
  if e[1]==2 and e[2]<=a: return e[2]
 if d<=0: return qs(b,s,a,be,30)
 ms=gen(b,s)
 if not ms: return -10000+pl
 if e and e[3] is not None: ms=sorted(ms,key=lambda m:m!=e[3])
 else: ms=sorted(ms,key=lambda m:-len(m[1]))
 o=a;bs=-99999;bm=None
 for m in ms:
  v=-sr(app(b,m),-s,d-1,-be,-a,pl+1)
  if v>bs: bs=v;bm=m
  if bs>a: a=bs
  if a>=be: TT[k]=(d,1,bs,bm);return bs
 TT[k]=(d,0 if bs>o else 2,bs,bm)
 return bs
def root(b,s,d):
 ms=gen(b,s);a=-99999;bm=ms[0]
 for m in ms:
  v=-sr(app(b,m),-s,d-1,-99999,-a,1)
  if v>a: a=v;bm=m
 return a,bm
def choose(b,s):
 ms=gen(b,s)
 if len(ms)==1: return ms[0]
 N[0]=0;bm=ms[0]
 try:
  for d in range(1,13):
   _,bm=root(b,s,d)
 except A: pass
 return bm
def sq(i): return "abcdefgh"[F[i]]+str(R[i]+1)
def ms(m): return "".join(sq(i) for i in m[0])
def post(p,bo):
 q=urllib.request.Request(U+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r: return json.load(r)
 except Exception as e: sys.exit(str(e))
M={"b":1,"B":2,"w":-1,"W":-2,".":0}
while True:
 g=post("/game",{})
 if g["status"]=="done": break
 while g["status"]=="your_move":
  f=g["position"].split();b=[M[c] for c in f[0]];s=1 if f[1]=="b" else -1
  m=ms(choose(b,s))
  if m not in g["legal_moves"]:
   print("mismatch",g["position"],g["legal_moves"],m,file=sys.stderr);m=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":m})
 print("game",g["game"],g.get("outcome"),g.get("reason"),file=sys.stderr)
