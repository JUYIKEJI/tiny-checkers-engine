import os,json,sys,urllib.request as H
U=os.environ['MAKEFUN_ENV_URL']
def P(p,d):
 q=H.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.load(H.urlopen(q))
def C(i):return 2*(i&3)+(i>>2&1)
def N(i):return chr(97+C(i))+str(i//4+1)
D=[]
for i in range(32):
 r=i>>2;c=C(i);x=[]
 for dr in(1,-1):
  for dc in(-1,1):
   h=r+dr;l=c+dc
   if 0<=h<8 and 0<=l<8:
    m=r+2*dr;n=c+2*dc;k=m*4+(n-(m&1))//2 if 0<=m<8 and 0<=n<8 else-1
    x.append((h*4+(l-(h&1))//2,k,dr))
 D.append(tuple(x))
def J(b,i,p,t,o):
 f=0
 for j,k,dr in D[i]:
  if k>=0 and(abs(p)>1 or dr==(1 if p>0 else-1)) and b[j]*p<0 and not b[k]:
   f=1;w=b[j];b[j]=0;b[i]=0;b[k]=p
   if abs(p)==1 and((k>>2)==7 if p>0 else(k>>2)==0):o.append(t+(k,))
   else:J(b,k,p,t+(k,),o)
   b[k]=0;b[i]=p;b[j]=w
 if not f and len(t)>1:o.append(t)
def G(b,s):
 o=[];v=[]
 for i,x in enumerate(b):
  if x*s>0:
   J(b,i,x,(i,),o)
   if not o:
    for j,k,dr in D[i]:
     if (abs(x)>1 or dr==(1 if x>0 else-1)) and not b[j]:v.append((i,j))
 return o or v
def A(b,m):
 p=b[m[0]];u=[]
 for a,c in zip(m,m[1:]):
  x=a>>2;v=c>>2
  if abs(v-x)==2:
   y=C(a);w=C(c);j=(x+v)//2*4+((y+w)//2-((x+v)//2&1))//2
   u.append((j,b[j]));b[j]=0
 b[m[0]]=0;e=m[-1];f=e>>2
 b[e]=2*p//abs(p) if abs(p)==1 and(f==7 if p>0 else f==0) else p
 return p,u
def Z(b,m,p,u):
 b[m[-1]]=0;b[m[0]]=p
 for j,q in u:b[j]=q
def E(b,s):
 v=0
 for i,x in enumerate(b):
  if x==1:v+=VM[i]
  elif x==2:v+=VK[i]
  elif x==-1:v-=VM[31-i]
  elif x==-2:v-=VK[31-i]
 return v*s
VM=[];VK=[]
for i in range(32):
 r=i>>2;c=C(i);VM.append(100+5*r+(8 if r==0 else 0));VK.append(150+6-abs(2*r-7)//2-abs(2*c-7)//2)
T={};K=[[]for _ in range(200)];W=0;L=0
class X(Exception):pass
def Q(b,s,a,be):
 global W;W+=1
 if W>L:raise X
 ms=G(b,s)
 if not ms:return-9999
 cp=[m for m in ms if abs((m[1]>>2)-(m[0]>>2))==2]
 if not cp:return E(b,s)
 cp.sort(key=len,reverse=True)
 for m in cp:
  q,u=A(b,m);v=-Q(b,-s,-be,-a);Z(b,m,q,u)
  if v>=be:return be
  if v>a:a=v
 return a
def S(b,s,d,a,be,p):
 global W;W+=1
 if W>L:raise X
 if d<=0:return Q(b,s,a,be)
 ms=G(b,s)
 if not ms:return-10000+p
 k=(tuple(b),s);e=T.get(k);tm=None
 if e and e[0]>=d:
  tm=e[3]
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  elif e[2]==2:be=min(be,e[1])
  if a>=be:return e[1]
 a0=a;v=-10001;bm=None;f=2
 ms.sort(key=lambda m:((m==tm)*4+(m in K[p])*2+len(m)),reverse=True)
 for j,m in enumerate(ms):
  q,u=A(b,m)
  if j:
   w=-S(b,-s,d-1,-a-1,-a,p+1)
   if a<w:w=-S(b,-s,d-1,-10001,-a,p+1)
  else:w=-S(b,-s,d-1,-be,-a,p+1)
  Z(b,m,q,u)
  if w>v:v=w;bm=m
  if v>=be:
   if abs((m[1]>>2)-(m[0]>>2))<2 and m not in K[p]:K[p]=[m]+K[p][:1]
   f=1;break
  if v>a:a=v;f=0
 T[k]=(d,v,f,bm)
 return v
def R(b,s):
 global W,L
 ms=G(b,s)
 if len(ms)==1:return ms[0]
 n=sum(x!=0 for x in b)
 L=20000 if n>=20 else 30000 if n>=12 else 40000
 if len(T)>150000:T.clear()
 W=0;best=ms[0]
 for d in range(1,80):
  try:
   a=-10001;bb=None
   for j,m in enumerate(ms):
    q,u=A(b,m)
    if j:
     v=-S(b,-s,d-1,-a-1,-a,1)
     if a<v:v=-S(b,-s,d-1,-10001,-a,1)
    else:v=-S(b,-s,d-1,-10001,-a,1)
    Z(b,m,q,u)
    if v>a:a=v;bb=m
   best=bb
   ms.sort(key=lambda m:m==bb,reverse=True)
  except X:break
 return best
def M():
 while 1:
  g=P('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   t=g['position'].split();b=[{'.':0,'b':1,'B':2,'w':-1,'W':-2}[c] for c in t[0]]
   s=1 if g['colour']=='black' else-1
   m=R(b,s)
   v=''.join(N(i) for i in m)
   try:g=P('/move',{'game':g['game'],'move':v})
   except Exception:
    print('FALLBACK',file=sys.stderr);g=P('/move',{'game':g['game'],'move':g['legal_moves'][0]})
   if g.get('status')=='over':print('game',g['game'],g.get('outcome'),g.get('reason'),file=sys.stderr)
if __name__=='__main__':M()
