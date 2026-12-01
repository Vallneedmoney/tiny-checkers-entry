import json,os,urllib.request as r
W=os.environ["MAKEFUN_ENV_URL"]
B=8000
M=100000
ST=[[-1]*4 for _ in range(32)];JB=[[0]*4 for _ in range(32)];MD=[[0]*32 for _ in range(32)]
SQ={}
DR=(range(4),range(2),range(2,4))
for q in range(32):
 SQ[1<<q]=q;y,z=q//4,(q%4)*2+(q//4&1)
 for d in range(4):
  a=1 if d<2 else-1;b=-1 if d%2==0 else 1
  u,v=y+a,z+b
  if 0<=u<8 and 0<=v<8:
   ST[q][d]=u*4+v//2;u+=a;v+=b
   if 0<=u<8 and 0<=v<8:JB[q][d]=1<<(u*4+v//2);MD[q][u*4+v//2]=1<<ST[q][d]
PM=b'/848000/155247736::7;>>:?@@@000/'
PK=b'*03-063-06936<9339<63960-360-30*'
N=0;G=0;A=0;P=0;TT={};KI=[[0,0] for _ in range(256)];HI=[[0]*1024 for _ in range(2)]
def C(u,n):return u>=28 if n else u<4
def j(q,w,k,d,o,t,a,x,n):
 f=0
 for e in d:
  l=JB[w][e]
  if not l or o&l:continue
  m=1<<ST[w][e]
  if not t&m:continue
  f=1;u=l.bit_length()-1;y=a|m
  if not k and C(u,n):x.append((q,u,y,1))
  else:j(q,u,k,d,o&~m,t&~m,y,x,n)
 if not f and a:x.append((q,w,a,0))
def E(u,t,k,n,z):
 o=u|t;x=[];m=u
 while m:
  b=m&-m;q=SQ[b];m^=b;g=(k>>q)&1;D=DR[0 if g else 1 if n else 2]
  if z:j(q,q,g,D,o^b,t,0,x,n)
  else:
   for d in D:
    w=ST[q][d]
    if w>=0 and not(o>>w)&1:x.append((q,w,0,0 if g else C(w,n)))
 return x
def V(b,w,k,n):
 a=e=o=0
 for m,d in((b,1),(w,-1)):
  while m:
   y=m&-m;h=SQ[y];m^=y;o+=1;u=(31-h,h)[d>0]
   if(k>>h)&1:a+=d*130;e+=d*(PK[u]-48)
   else:a+=d*100;e+=d*(PM[u]-48)
 t=a+e+a*(24-o)//96
 return t if n else -t
def U(b,w,k,n,v):
 f,t,p,y=v;q=1<<f;z=1<<t;e=(k>>f)&1
 if n:b^=q|z;w&=~p
 else:w^=q|z;b&=~p
 k&=~p
 if y:k|=z
 elif e:k^=q|z
 return b,w,k
def f(b,w,k,n,d,a,e,p,q):
 global N,A
 N+=1
 if G and N>G:A=1;return 0
 if q>=40:return 0
 if p+P>=400:return 0
 u,v=(b,w)if n else(w,b);y=E(u,v,k,n,1)
 if not y:
  if d<=0:return V(b,w,k,n)
  y=E(u,v,k,n,0)
  if not y:return-M+p
 if d<0:d=0
 t=(b,w,k,n,q);u=TT.get(t);m=0
 if u:
  if u[0]>=d:
   z=u[1]
   if z>M-256:z-=p
   elif z<-M+256:z+=p
   if u[2]==1 and z>=e or u[2]==2 and z<=a or not u[2]:return z
  m=u[3]
 L=KI[p];H=HI[n];o=[]
 for x in y:
  F,T,C,Y=x
  if x==m:S=10000000
  elif C:S=100000*C.bit_count()+30000*(C&k).bit_count()+(500 if Y else 0)
  elif x in L:S=9000-1000*(x==L[1])
  else:S=H[F*32+T]
  o.append((-S,x))
 o.sort()
 a0=a;B2=-M-1
 for i,x in enumerate(o):
  x=x[1];b2,w2,k2=U(b,w,k,n,x);q2=0 if x[2] else q+1
  if i==0:z=-f(b2,w2,k2,not n,d-1,-e,-a,p+1,q2)
  else:
   R=d-2 if d>=3 and i>=3 and not x[2] and not x[3] else d-1
   z=-f(b2,w2,k2,not n,R,-a-1,-a,p+1,q2)
   if a<z<e:z=-f(b2,w2,k2,not n,d-1,-e,-a,p+1,q2)
  if A:return 0
  if z>B2:B2=z;B3=x
  if z>a:a=z
  if a>=e:
   if not x[2] and not x[3]:
    if L[0]!=x:L[1]=L[0];L[0]=x
    H[x[0]*32+x[1]]+=d*d+1
   break
 z=B2
 if z>M-256:z+=p
 elif z<-M+256:z-=p
 TT[t]=(d,z,(B2>=e)+2*(B2<=a0),B3)
 return B2
def H(o,l):
 global N,A,G,P
 t=o.split();b=w=k=0
 for i,y in enumerate(t[0]):
  z=1<<i
  if y in 'bB':b|=z
  elif y in 'wW':w|=z
  if y.isupper():k|=z
 n=t[1]=='b';q=int(t[2]);r=[]
 for s in l:
  t=[(int(s[i+1])-1)*4+(ord(s[i])-97)//2 for i in range(0,len(s),2)];Co=0
  for u,v in zip(t,t[1:]):Co|=MD[u][v]
  r.append(((t[0],t[-1],Co,0 if(k>>t[0])&1 else C(t[-1],n)),s))
 if len(r)==1:return r[0][1]
 if len(TT)>300000:TT.clear()
 O=r;Y=r[0][1]
 for d in range(1,17):
  N=0;A=0;G=0 if d==1 else B;E=-M-1;S2=[]
  for i,(v,s) in enumerate(O):
   b2,w2,k2=U(b,w,k,n,v);q2=0 if v[2] else q+1
   if i==0:z=-f(b2,w2,k2,not n,d-1,-M-1,-E,1,q2)
   else:
    z=-f(b2,w2,k2,not n,d-1,-E-1,-E,1,q2)
    if z>E:z=-f(b2,w2,k2,not n,d-1,-M-1,-E,1,q2)
   if A:break
   S2.append((-z,i,v,s))
   if z>E:E=z
  if A:break
  S2.sort()
  O=[(v,s) for _,_,v,s in S2];Y=O[0][1]
  if-S2[0][0]>=M-256:break
 return Y
def p(a,b):return json.load(r.urlopen(W+a,json.dumps(b).encode()))
while 1:
 t=p("/game",{})
 if t["status"]=="done":break
 while t["status"]=="your_move":
  P=t["plies"]
  t=p("/move",{"game":t["game"],"move":H(t["position"],t["legal_moves"])})
