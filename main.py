import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
S=[-1]*128;I=[1<<i for i in range(32)]
Q=bytes([0,9,5,9,1,1,1,0,2,6,6,3,5,8,8,4,7,11,11,8,12,15,15,11,16,17,17,17,1,1,1,0,0,6,9,3,6,12,9,3,6,12,15,9,12,18,15,9,9,15,18,12,9,15,12,6,3,9,12,6,3,9,6,0])
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(a,b) in enumerate(((-1,1),(1,1),(-1,-1),(1,-1))):
  x=r+b;y=f+a
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y>>1)
J=[S[S[q]*4+(q&3)] if S[q]>=0 else -1 for q in range(128)]
T={};N=0;L=1<<62;Y=[0]*256;H=[0]*2048
class E(Exception):pass
def D(g,s):return (0,3) if g else ((0,1) if s==0 else (2,3))
def j(q,g,a,b,o,t,k,p,c,m,n):
 y=0
 for d in range(a,b+1):
  l=J[q*4+d]
  if l<0 or o&I[l]:continue
  v=S[q*4+d]
  if not t&I[v]:continue
  y=1;w=k|I[v]
  if not g and c&I[l]:m.append(p|l<<5|1024);n.append(w)
  else:j(l,g,a,b,o&~I[v],t&~I[v],w,p,c,m,n)
 if not y and k:m.append(p|q<<5);n.append(k)
def h(b,w,k,s):
 u=b if s==0 else w;v=w if s==0 else b;o=b|w;c=15<<28 if s==0 else 15;m=[];n=[];z=u
 while z:
  l=z&-z;q=l.bit_length()-1;z^=l;g=k&l;f,e=D(g,s);j(q,g,f,e,o&~l,v,0,q,c,m,n)
 if m:return m,n
 z=u
 while z:
  l=z&-z;q=l.bit_length()-1;z^=l;g=k&l;f,e=D(g,s)
  for d in range(f,e+1):
   t=S[q*4+d]
   if t>=0 and not o&I[t]:m.append(q|t<<5|(1024 if not g and c&I[t] else 0));n.append(0)
 return m,n
def e(b,w,k,s):
 a=0;v=0
 for z,m in ((b,1),(w,-1)):
  while z:
   l=z&-z;t=l.bit_length()-1;z^=l;a+=m*(130 if k&l else 100);v+=m*(((Q[32+t]-6) if k&l else (Q[t]-1)) if m>0 else ((Q[63-t]-6) if k&l else (Q[31-t]-1)))
 y=a+v+int(a*(24-(b|w).bit_count())/96)
 return y if s==0 else -y
def a(b,w,k,s,f,t,c,o):
 d=b^I[f]|I[t] if s==0 else b&~c;g=w&~c if s==0 else w^I[f]|I[t];z=k&~c
 if k&I[f]:z^=I[f]|I[t]
 elif o:z|=I[t]
 return d,g,z
def n(b,w,k,s,q,d,A,B,p):
 global N
 N+=1
 if N>=L:raise E
 if q>=40:return 0
 Z=(b,w,k,s,q);v=T.get(Z);t=-1;u=0
 if v:
  if v[0]>=d:
   y=v[1]-(p if v[1]>99800 else -p if v[1]<-99800 else 0)
   if v[2]==1 or v[2]==2 and y>=B or v[2]==3 and y<=A:return y
  t=v[3];u=v[4]
 m,c=h(b,w,k,s);f=len(m)
 if f==0:return -100000+p
 if d<=0 and not c[0]:return e(b,w,k,s)
 o=[(1<<60 if z==t and y==u else (1<<50)+((y.bit_count()*4+(y&k).bit_count())*2)+(1 if z&1024 else 0) if y else (1<<40) if z&1024 else (1<<30)+1 if z==Y[p*2] else (1<<30) if z==Y[p*2+1] else H[s*1024+(z&1023)]) for z,y in zip(m,c)]
 r=sorted(range(f),key=o.__getitem__,reverse=True)
 B0=-100001;D=m[0];F=c[0];A0=A
 for i in r:
  z=m[i];y=c[i];g,w2,k2=a(b,w,k,s,z&31,z>>5&31,y,z&1024!=0);y2=-n(g,w2,k2,s^1,0 if y else q+1,d-1,-B,-A,p+1)
  if y2>B0:B0=y2;D=z;F=y
  if y2>A:A=y2
  if A>=B:
   if y==0 and not z&1024:
    if Y[p*2]!=z:Y[p*2+1]=Y[p*2];Y[p*2]=z
    H[s*1024+(z&1023)]+=d*d+1
   break
 y=B0+(p if B0>99800 else -p if B0<-99800 else 0)
 T[Z]=(d,y,1+(B0>=B)+2*(B0<=A0),D,F)
 return B0
def r(b,w,k,s,q,l):
 global N,L
 if len(l)==1:return l[0][2]
 Y[:]=[0]*256;H[:]=[0]*2048;N=0;o=[*range(len(l))];z=l[0];d=1
 while 1:
  L=15000*(d>1)or 1<<62;x=[0]*len(l)
  try:
   A=-100001
   for i in o:
    m,c=l[i][0],l[i][1];g,w2,k2=a(b,w,k,s,m&31,m>>5&31,c,m&1024!=0);y=-n(g,w2,k2,s^1,0 if c else q+1,d-1,-100001,-A,1);x[i]=y
    if y>A:A=y
  except E:break
  o.sort(key=x.__getitem__,reverse=True);z=l[o[0]]
  d+=1
 return z[2]
def p(t,y={}):
 q=u.Request(U+t,json.dumps(y).encode())
 with u.urlopen(q) as x:return json.load(x)
def c(g):
 y=g["position"].split();b=w=k=0
 for i,t in enumerate(y[0]):
  if t=='b':b|=I[i]
  elif t=='B':b|=I[i];k|=I[i]
  elif t=='w':w|=I[i]
  elif t=='W':w|=I[i];k|=I[i]
 u2=y[1]!='b';q=int(y[2]);l=[]
 for t in g["legal_moves"]:
  z=[(int(t[i+1])-1)*4+((ord(t[i])-97)>>1) for i in range(0,len(t),2)];v=0
  for a2,b2 in zip(z,z[1:]):
   if abs((b2>>2)-(a2>>2))==2:v|=I[((a2>>2)+(b2>>2))//2*4+(((a2&3)*2+((a2>>2)&1)+(b2&3)*2+((b2>>2)&1))//2)>>1]
  o=y[0][z[0]] in 'bw' and ((not u2 and z[-1]>=28) or (u2 and z[-1]<4))
  l.append((z[0]|z[-1]<<5|(1024 if o else 0),v,t))
 return r(b,w,k,+u2,q,l)
while True:
 g=p("/game")
 if g["status"]=="done":break
 T.clear()
 while g["status"]=="your_move":g=p("/move",{"game":g["game"],"move":c(g)})
