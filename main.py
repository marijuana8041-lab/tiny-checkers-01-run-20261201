import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
N=[F[(i%4)*2+(i//4)%2]+str(i//4+1) for i in range(32)]
D=[(1,-1),(1,1),(-1,-1),(-1,1)]
S=[];J=[]
for q in range(32):
 r=q//4;f=(q%4)*2+r%2;s=[];j=[]
 for dr,df in D:
  r1,f1=r+dr,f+df
  s.append(r1*4+f1//2 if 0<=r1<8 and 0<=f1<8 and (f1+r1)%2==0 else -1)
  r2,f2=r+2*dr,f+2*df
  j.append(r2*4+f2//2 if 0<=r2<8 and 0<=f2<8 and (f2+r2)%2==0 else -1)
 S.append(s);J.append(j)
TT={};ND=[0];LIM=12000
class AB(Exception):pass
def dirs(p,s):
 return range(4) if abs(p)==2 else (0,1) if s>0 else (2,3)
def gen(b,s):
 C=[]
 for q,p in enumerate(b):
  if p*s<=0:continue
  def R(q,pa,tk,pc):
   m=False
   for d in dirs(pc,s):
    t=S[q][d]
    if t>=0 and b[t]*s<0:
     l=J[q][d]
     if l>=0 and b[l]==0:
      m=True;v=b[t];b[q]=0;b[t]=0;b[l]=pc
      if (pc==1 and l>=28) or (pc==-1 and l<4):C.append((pa+(l,),tk+(t,)))
      else:R(l,pa+(l,),tk+(t,),pc)
      b[q]=pc;b[t]=v;b[l]=0
   if tk and not m:C.append((pa,tk))
  R(q,(q,),(),p)
 if C:return C
 Q=[]
 for q,p in enumerate(b):
  if p*s>0:
   for d in dirs(p,s):
    t=S[q][d]
    if t>=0 and b[t]==0:Q.append(((q,t),()))
 return Q
def app(b,m):
 pa,tk=m;pc=b[pa[0]];b[pa[0]]=0;vs=[b[t] for t in tk]
 for t in tk:b[t]=0
 e=pa[-1];b[e]=2 if pc==1 and e>=28 else -2 if pc==-1 and e<4 else pc
 return pc,vs
def und(b,m,pc,vs):
 pa,tk=m;b[pa[-1]]=0;b[pa[0]]=pc
 for t,v in zip(tk,vs):b[t]=v
def ev(b):
 t=0
 for q,p in enumerate(b):
  if p:
   r=q//4
   if p==1:t+=100+6*r+(4 if r==0 else 0)
   elif p==-1:t-=100+6*(7-r)+(4 if r==7 else 0)
   elif p==2:t+=165+(4 if 2<=r<=5 else 0)
   else:t-=165+(4 if 2<=r<=5 else 0)
 return t
def qse(b,s,a,be,pl):
 ND[0]+=1
 if ND[0]>LIM:raise AB
 st=s*ev(b)+3
 if st>=be:return be
 if st>a:a=st
 if pl>30:return a
 for m in gen(b,s):
  if not m[1]:continue
  pc,vs=app(b,m);sc=-qse(b,-s,-be,-a,pl+1);und(b,m,pc,vs)
  if sc>=be:return be
  if sc>a:a=sc
 return a
def srch(b,s,d,a,be,pl):
 ND[0]+=1
 if ND[0]>LIM:raise AB
 if d<=0:return qse(b,s,a,be,pl)
 ms=gen(b,s)
 if not ms:return -9999+pl
 k=(tuple(b),s);e=TT.get(k);tm=None
 if e and e[1]>=d:
  if e[2]==0:return e[0]
  if e[2]==1 and e[0]>=be:return e[0]
  if e[2]==2 and e[0]<=a:return e[0]
  tm=e[3]
 o=a
 ms.sort(key=lambda m:(m!=tm,-len(m[1])))
 bm=None
 for m in ms:
  pc,vs=app(b,m);sc=-srch(b,-s,d-1,-be,-a,pl+1);und(b,m,pc,vs)
  if sc>=be:TT[k]=(sc,d,1,m);return sc
  if sc>a:a=sc;bm=m
 TT[k]=(a,d,0 if a>o else 2,bm)
 return a
def post(p,body):
 r=u.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception as e:sys.exit(f"{p}: {e}")
def choose(pos,legal):
 f=pos.split();b=[0]*32
 for i,c in enumerate(f[0]):
  b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(c,0)
 s=1 if f[1]=="b" else -1
 ms=gen(b,s)
 mp={"".join(N[q] for q in m[0]):m for m in ms}
 if set(mp)!=set(legal):
  print("gen mismatch",sorted(set(mp)^set(legal)),file=sys.stderr)
  return sorted(legal,key=lambda m:(-(len(m)//2-1),m))[0]
 if len(ms)==1:return legal[0]
 best=ms[0];ND[0]=0
 for d in (2,4,6,8,10,12):
  try:
   a=-99999;bm=None;od=[best]+[m for m in ms if m!=best]
   for m in od:
    pc,vs=app(b,m);sc=-srch(b,-s,d-1,-99999,-a,1);und(b,m,pc,vs)
    if sc>a:a=sc;bm=m
   if bm:best=bm
  except AB:break
 return "".join(N[q] for q in best[0])
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
