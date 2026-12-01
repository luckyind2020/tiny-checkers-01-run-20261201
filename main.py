import os,json as j,urllib.request as u
A=[]
for i in range(32):
 r=i//4;f=i%4*2+(r&1);t=[]
 for d in(-1,1):
  for e in(-1,1):
   j=-1;k=-1;r2=r+d;f2=f+e;r3=r+2*d;f3=f+2*e
   if 0<=r2<8 and 0<=f2<8 and(r2+f2)%2==0:j=r2*4+(f2-(r2&1))//2
   if 0<=r3<8 and 0<=f3<8 and(r3+f3)%2==0:k=r3*4+(f3-(r3&1))//2
   if j>=0:t.append((j,k,d))
 A.append(tuple(t))
K=tuple((16-abs(4*(i%4)+2*(i//4&1)-7)-abs(2*(i//4)-7))//2 for i in range(32))
M={'b':1,'B':2,'w':3,'W':4,'.':0}
def H(a,z):
 ra=a//4;fa=2*(a%4)+(ra&1);rb=z//4;fc=2*(z%4)+(rb&1)
 mr=(ra+rb)//2;mf=(fa+fc)//2
 return mr*4+(mf-(mr&1))//2
def J(b,i,p,s,h,o):
 for j,k,d in A[i]:
  if k<0:continue
  q=b[j]
  if q and b[k]==0 and q//3!=s//3:
   if p==1 and d<0:continue
   if p==3 and d>0:continue
   b[i]=0;b[j]=0
   c=(p==1 and k//4==7)or(p==3 and k//4==0)
   b[k]=p+1 if c else p
   h.append(k)
   if c:o.append(tuple(h))
   else:
    n=len(o);J(b,k,p,s,h,o)
    if len(o)==n:o.append(tuple(h))
   h.pop();b[k]=0;b[j]=q;b[i]=p
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and(p<3)==(s==1):J(b,i,p,s,[i],c)
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p and(p<3)==(s==1):
   for j,k,d in A[i]:
    if b[j]==0:
     if p==1 and d<0:continue
     if p==3 and d>0:continue
     o.append((i,j))
 return o
def P(b,m):
 p=b[m[0]];c=[];b[m[0]]=0
 for a,z in zip(m,m[1:]):
  if abs(z//4-a//4)==2:
   g=H(a,z)
   c.append((g,b[g]));b[g]=0
 w=(p==1 and m[-1]//4==7)or(p==3 and m[-1]//4==0)
 b[m[-1]]=p+1 if w else p
 return c,w,p
def U(b,m,c,w,p):
 b[m[-1]]=0
 for g,q in c:b[g]=q
 b[m[0]]=p
def E(b,s):
 v=0
 for i,p in enumerate(b):
  if p==1:v+=100+(i//4)*6
  elif p==2:v+=250+K[i]*2
  elif p==3:v-=100+(7-i//4)*6
  elif p==4:v-=250+K[i]*2
 return v if s==1 else -v
class X(Exception):pass
class N:
 def __init__(s):s.n=0;s.t={};s.k=[[None]*2 for _ in range(64)];s.b=30000
 def q(s,b,z,a,y,l):
  s.n+=1
  if s.n>s.b:raise X()
  t=E(b,z)
  if t>=y:return y
  if t>a:a=t
  c=G(b,z)
  if c and abs(c[0][1]//4-c[0][0]//4)==2:
   for m in c:
    d,w,p=P(b,m)
    try:v=-s.q(b,3 if z==1 else 1,-y,-a,l+1)
    finally:U(b,m,d,w,p)
    if v>=y:return y
    if v>a:a=v
  return a
 def r(s,b,z,d,a,y,l):
  s.n+=1
  if s.n>s.b:raise X()
  if d<=0:return s.q(b,z,a,y,l)
  e=s.t.get((bytes(b),z));m2=None
  if e:
   if e[0]>=d:
    if e[2]==0:return e[1]
    if e[2]==1 and e[1]<=a:return e[1]
    if e[2]==2 and e[1]>=y:return e[1]
   m2=e[3]
  v=G(b,z)
  if not v:return -10**5+l
  def o(m):
   if m==m2:return(0,0,0)
   w=0
   for x,z2 in zip(m,m[1:]):
    if abs(z2//4-x//4)==2:
     g=b[H(x,z2)]
     w+=250 if g in(2,4)else 100
   w2=(b[m[0]]==1 and m[-1]//4==7)or(b[m[0]]==3 and m[-1]//4==0)
   return(1,-w,0)if w else(2,0 if m in s.k[l]else 1,-w2)
  v.sort(key=o)
  B=-10**9;f=1;B2=v[0]
  for m in v:
   d2,w,p=P(b,m)
   try:g=-s.r(b,3 if z==1 else 1,d-1,-y,-a,l+1)
   finally:U(b,m,d2,w,p)
   if g>B:B=g;B2=m
   if B>a:a=B;f=0
   if a>=y:
    if len(m)==2 and m!=s.k[l][0]:s.k[l][1]=s.k[l][0];s.k[l][0]=m
    f=2;break
  s.t[(bytes(b),z)]=(d,B,f,B2)
  return B
 def best(s,b,z):
  m=G(b,z)
  if not m:return None
  if len(m)==1:return m[0]
  n=sum(1 for x in b if x)
  s.b=25e3 if n>16 else 45e3 if n>10 else 90e3
  s.n=0;s.t={}
  B=m[0]
  for d in range(1,13):
   try:
    C=a=-10**9;B2=B
    for x in m:
     d2,w,p=P(b,x)
     try:g=-s.r(b,3 if z==1 else 1,d-1,-10**9,-a,1)
     finally:U(b,x,d2,w,p)
     if g>C:C=g;B2=x
     if g>a:a=g
    B=B2
   except X:break
  return B
E1=N()
V=os.environ['MAKEFUN_ENV_URL']
def post(p,o):
 r=u.Request(V+p,data=j.dumps(o).encode(),headers={'Content-Type':'application/json'})
 return j.load(u.urlopen(r))
while True:
 g=post('/game',{})
 if g['status']=='done':break
 if g['status']!='your_move':continue
 a=g['position'].split()[0]
 b=[M[ch] for ch in a];me=1 if g['colour']=='black' else 3
 m=E1.best(b,me)
 s=''.join(chr(97+2*(i%4)+(i//4&1))+str(i//4+1)for i in m)if m else ''
 L=g.get('legal_moves')or[]
 if L and s not in L:s=L[0]
 try:post('/move',{'game':g['game'],'move':s})
 except Exception:
  if L:
   try:post('/move',{'game':g['game'],'move':L[0]})
   except Exception:pass
