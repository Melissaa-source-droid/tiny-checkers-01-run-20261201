import json,os,sys,urllib.request as u
U=os.getenv("MAKEFUN_ENV_URL") or sys.exit("no env")
N=[]
for i in range(32):
 r,c=i//4,i%4;f=2*c+(r&1);d=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  r2,f2=r+dr,f+df;d.append(r2*4+(f2-(r2&1))//2 if 0<=r2<8 and 0<=f2<8 and (f2-r2)%2==0 else -1)
 N.append(d)
PM=[0]*32;PK=[0]*32
for i in range(32):
 r,c=i//4,i%4;f=2*c+(r&1);PM[i]=[0,0,2,4,7,11,16,0][r]+3*(2<=r<=5 and 2<=f<=5)-(f in(0,7))+(8*(f in(2,6))+4*(f==4))*(r==0);PK[i]=3*(min(f,7-f)+min(r,7-r))-6
T={};ND=0;R={};LIM=40000;K=[[0,0] for _ in range(16)];H={}
class X(Exception):pass
def idx(n):r=int(n[1])-1;return r*4+((ord(n[0])-97)-(r&1))//2
def ev(b):
 s=0;n=0
 for i,v in enumerate(b):
  if v:n+=1
  if v==1:s+=100+PM[i]
  elif v==2:s+=300+PK[i]
  elif v==-1:s-=100+PM[31-i]
  elif v==-2:s-=300+PK[31-i]
 return s+s*(24-n)//96
def J(b,i,p,a,cs,o):
 f=0
 for d in((0,1) if p==1 else(2,3) if p==-1 else(0,1,2,3)):
  j=N[i][d]
  if j>=0 and b[j]*p<0:
   l=N[j][d]
   if l>=0 and not b[l]:
    f=1;x=b[j];b[j]=0;b[i]=0
    if(p==1 and l//4==7)or(p==-1 and l//4==0):b[l]=p*2;o.append((a,l,cs+(j,),1))
    else:b[l]=p;J(b,l,p,a,cs+(j,),o)
    b[l]=0;b[i]=p;b[j]=x
 if not f and cs:o.append((a,i,cs,0))
def gen(b,s):
 o=[]
 for i,v in enumerate(b):
  if v*s>0:J(b,i,v,i,(),o)
 if o:o.sort(key=lambda m:(-len(m[2]),-m[3]));return o
 for i,v in enumerate(b):
  if v*s>0:
   for d in((0,1) if v==1 else(2,3) if v==-1 else(0,1,2,3)):
    l=N[i][d]
    if l>=0 and not b[l]:o.append((i,l,(),1 if(v==1 and l//4==7)or(v==-1 and l//4==0)else 0))
 o.sort(key=lambda m:-m[3]);return o
def ap(b,m):
 c=b[:];p=c[m[0]];c[m[0]]=0
 for j in m[2]:c[j]=0
 c[m[1]]=p*2 if m[3] else p;return c
def qs(b,s,a,be,nc):
 if nc>=40:return 0
 v=ev(b)*s
 if v>=be:return be
 if v>a:a=v
 ms=gen(b,s)
 if not ms:return-10000
 for m in ms:
  if not m[2]:break
  v=-qs(ap(b,m),-s,-be,-a,0)
  if v>a:a=v
  if a>=be:break
 return a
def ab(b,s,d,a,be,nc):
 global ND
 ND+=1
 if ND>LIM:raise X
 if nc>=40:return 0
 if d<=0:return qs(b,s,a,be,nc)
 ms=gen(b,s)
 if not ms:return-10000+d
 e=None
 if d>=2:
  k=(bytes(v+2 for v in b),s);e=T.get(k)
  if e and e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1 and e[1]>a:a=e[1]
   if e[2]==2 and e[1]<be:be=e[1]
   if a>=be:return e[1]
  ms.sort(key=lambda m:(-len(m[2]),-m[3],-H.get((m[0],m[1]),0)))
  if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 for q in K[d]:
  if q in ms:ms.remove(q);ms.insert(1,q)
 bs=-100000;bm=ms[0];a0=a
 for m in ms:
  v=-ab(ap(b,m),-s,d-1,-be,-a,0 if m[2] else nc+1)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=be:
   if not m[2]:K[d][1]=K[d][0];K[d][0]=m;H[(m[0],m[1])]=H.get((m[0],m[1]),0)+d*d
   break
 if d>=2:T[k]=(d,bs,0 if bs>a0 and bs<be else 1 if bs>=be else 2,bm)
 return bs
def post(p,y):
 r=u.Request(U+p,json.dumps(y).encode(),{"content-type":"application/json"})
 try:
  with u.urlopen(r) as z:return json.load(z)
 except Exception as e:sys.exit(p+":"+str(e))
def choose(pos,legal):
 global ND
 f=pos.split();b=[{"b":1,"B":2,"w":-1,"W":-2}.get(ch,0) for ch in f[0]]
 s=1 if f[1]=="b" else -1;nc=int(f[2]);n=sum(1 for v in b if v)
 if n<=14:k=bytes(v+2 for v in b);R[k]=R.get(k,0)+1
 if len(legal)==1:return legal[0]
 if len(T)>300000:T.clear()
 ms=[]
 for mv in legal:
  q=[mv[i:i+2] for i in range(0,len(mv),2)];a=idx(q[0]);t=idx(q[-1]);cs=[]
  for x,y in zip(q,q[1:]):
   if abs(int(y[1])-int(x[1]))==2:cs.append(idx(chr((ord(x[0])+ord(y[0]))//2)+str((int(x[1])+int(y[1]))//2)))
  p=b[a];ms.append([0,(a,t,tuple(cs),1 if(p==1 and t//4==7)or(p==-1 and t//4==0)else 0),mv])
 D=8 if n>14 else 10 if n>10 else 14;ND=0;best=ms[0][2]
 for d in range(2,D+1):
  try:
   for e in ms:e[0]=-ab(ap(b,e[1]),-s,d-1,-99999,99999,0 if e[1][2] else nc+1)
   ms.sort(key=lambda e:-e[0]);best=ms[0][2]
  except X:break
 for e in ms:
  k=bytes(v+2 for v in ap(b,e[1]))
  if k in R:e[0]-=30*R[k]
  if nc>=20 and e[1][2]:e[0]+=20
 ms.sort(key=lambda e:-e[0]);return ms[0][2]
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
