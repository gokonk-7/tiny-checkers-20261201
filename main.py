import json,os,urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL") or exit("no env")
# Checkers engine.
S=[[-1]*4 for _ in range(32)];KG=[]
MN=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[q][d]=x*4+(y>>1)
 KG.append(3*(min(f,7-f)+min(r,7-r))-6)
B=W=K=s=q=y=0
u=[];D={};KL=[(0,0)]*256
I=0;L=0;Z=0
def bits(b):
 while b:
  z=b&-b;b^=z;yield z.bit_length()-1
def parse(x):
 global B,W,K,s,q,y,u
 bd,sd,qd=x.split();B=W=K=0;q=int(qd);s=sd=="w";y=0;u=[]
 for i,c in enumerate(bd):
  if c in "bB":B|=1<<i
  elif c in "wW":W|=1<<i
  if c in "BW":K|=1<<i
_o=[];_w=set()
def add(mm,v):
 if (mm,v) not in _w:_w.add((mm,v));_o.append((mm,v))
def jump(frm,cur,king,occ,foe,caps):
 d=0;lo,hi=(0,3) if king else ((0,1) if s==0 else (2,3))
 for x in range(lo,hi+1):
  h=S[cur][x];w=S[h][x] if h>=0 else -1
  if w<0 or (occ>>w)&1 or (foe>>h)&1==0:continue
  d=1;v2=caps|(1<<h)
  if not king and (w>=28 if s==0 else w<4):add(frm|(w<<5)|1024,v2)
  else:jump(frm,w,king,occ&~(1<<h),foe&~(1<<h),v2)
 if not d and caps:add(frm|(cur<<5),caps)
def gen():
 global _o,_w
 own=B if s==0 else W;foe=W if s==0 else B;emp=~(B|W)
 _o=[];_w=set();_q=[]
 for sq in bits(own):
  king=(K>>sq)&1
  jump(sq,sq,king,(B|W)&~(1<<sq),foe,0)
  for d in range(4) if king else (range(2) if s==0 else range(2,4)):
   t=S[sq][d]
   if t>=0 and (emp>>t)&1:_q.append((sq|(t<<5)|(1024 if not king and (t>=28 if s==0 else t<4) else 0),0))
 if _o:return _o,1
 return _q,0
def make(m,c):
 global B,W,K,s,q,y
 u.append((B,W,K,s,q,y))
 f=m&31;g=(m>>5)&31;cr=(m>>10)&1
 a,b=1<<f,1<<g
 if s:W=(W^a)|b;B&=~c
 else:B=(B^a)|b;W&=~c
 K=(K&~c)^((a|b) if (K>>f)&1 else b if cr else 0)
 q=0 if c else q+1;s=1-s;y+=1
def ev():
 m=n=p=0
 for bd,sg in((B,1),(W,-1)):
  for i in bits(bd):
   n+=1;j=i if sg>0 else 31-i
   if (K>>i)&1:m+=sg*200;p+=sg*KG[j]
   else:m+=sg*100;p+=sg*MN[j]
 e=m+p+int(m*(24-n)/96)
 return e if s==0 else -e
def order(w,ply,tm,tc):
 w.sort(key=lambda mc:-(6000000 if mc==(tm,tc) else 5000000+mc[1].bit_count()*8+(mc[0]>>10&1) if mc[1] else 4000000 if mc[0]>>10&1 else 3000001 if KL[ply*2]==mc else 3000000 if KL[ply*2+1]==mc else 0))
 return w
def search(d,a,b,ply):
 global I,Z,B,W,K,s,q,y
 I+=1
 if L and I>=L:Z=1;return 0
 if q>=40:return 0
 w,cp=gen()
 if not w:return -100000+ply
 if y>=400:return 0
 if ply>=128 or (d<=0 and not cp):return ev()
 key=(B,W,K,s,q,400-y if y>=272 else 0)
 ed,ez,ef,tm,tc=D.get(key,(-1,0,0,-1,0))
 a0=a;bs=-100000;fm=w[0];gm=0
 if ed>=d and (ef==1 or ef==2 and ez>=b or ef==3 and ez<=a):return ez
 w=order(w,ply,tm,tc)
 for mm,c in w:
  make(mm,c);z=-search(d-1,-b,-a,ply+1);B,W,K,s,q,y=u.pop()
  if Z:return 0
  if z>bs:bs=z;fm=mm;gm=c
  if z>a:a=z
  if a>=b:
   k2=ply*2;KL[k2+1]=KL[k2];KL[k2]=(mm,0)
   break
 D[key]=(d,bs,3 if bs<=a0 else 2 if bs>=b else 1,fm,gm)
 return bs
def root(budget=3000):
 global D,I,L,Z,B,W,K,s,q,y
 D={};w,cp=gen()
 if len(w)==1:return w[0]
 oo=[(mm,c,0) for mm,c in w];b=oo[0]
 for d in range(1,65):
  L=0 if d==1 else budget;I=0;Z=0;a=-100000
  for i,(mm,c,_) in enumerate(oo):
   make(mm,c);z=-search(d-1,-100000,-a,1);B,W,K,s,q,y=u.pop()
   if Z:break
   oo[i]=(mm,c,z)
   if z>a:a=z
  if Z:break
  oo.sort(key=lambda x:-x[2]);b=oo[0]
  if b[2]>99871:break
 return b[0],b[1]
def post(p,body):
 q=R.Request(U+p,data=json.dumps(body).encode())
 try:
  with R.urlopen(q) as x:return json.load(x)
 except R.HTTPError as e:exit(e)
def mv(x):
 qq=[(ord(b)-49)*4+((ord(a)-97)>>1) for a,b in zip(x[::2],x[1::2])]
 c=0
 for a,b in zip(qq,qq[1:]):
  for d in range(4):
   h=S[a][d]
   if h>=0 and S[h][d]==b:c|=1<<h
 return qq[0],qq[-1],c
def go(x,legal):
 parse(x);m0,m1=root()
 for xx in legal:
  f,g,c=mv(xx)
  if (f,g,c)==(m0&31,m0>>5&31,m1):return xx
 return legal[0]
if __name__=="__main__":
 while True:
  st=post("/game",{})
  if st["status"]=="done":break
  while st["status"]=="your_move":
   st=post("/move",{"game":st["game"],"move":go(st["position"],st["legal_moves"])})
