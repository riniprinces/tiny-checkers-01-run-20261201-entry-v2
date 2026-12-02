import json,os,sys,urllib.request as r
E=os.environ.get('MAKEFUN_ENV_URL') or sys.exit('no env')
F='abcdefgh'
N=[0];B=20000;T={}
NB=[]
for i in range(32):
 q=i//4;f=(i%4)*2+q%2;t=[]
 for a,b in((-1,-1),(-1,1),(1,-1),(1,1)):
  x,y=f+a,q+b
  if 0<=x<8 and 0<=y<8:
   j=y*4+(x-y%2)//2;x2,y2=f+2*a,q+2*b
   k=y2*4+(x2-y2%2)//2 if 0<=x2<8 and 0<=y2<8 else -1
   t.append((j,k,b))
 NB.append(t)
def P(p,b):
 q=r.Request(E+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 return json.load(r.urlopen(q,timeout=9))
def sq(i):return F[(i%4)*2+(i//4)%2]+str(i//4+1)
def ms(m):return ''.join(map(sq,m[0]))
def pa(p):
 s=p.split();b=[0]*32
 for i,c in enumerate(s[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(c,0)
 return b,1 if s[1]=='b' else -1
def jm(b,s,i,p,ph,ta,o):
 m=0
 for j,k,dr in NB[i]:
  if k<0 or b[k] or b[j]*s>=0 or(abs(p)==1 and dr!=s):continue
  v=b[j];b[j]=0;b[i]=0;c=abs(p)==1 and((k//4==7)if s>0 else(k//4==0))
  b[k]=2*s if c else p
  if c:o.append((ph+(k,),ta+((j,v),)));m=1
  elif jm(b,s,k,b[k],ph+(k,),ta+((j,v),),o):m=1
  else:o.append((ph+(k,),ta+((j,v),)));m=1
  b[k]=0;b[j]=v;b[i]=p
 return m
def gn(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:jm(b,s,i,p,(i,),(),c)
 if c:return c
 q=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  for j,k,dr in NB[i]:
   if not b[j] and(abs(p)==2 or dr==s):q.append(((i,j),()))
 return q
def ev(b):
 t=0
 for i,p in enumerate(b):
  if p:
   q=i//4;f=(i%4)*2+q%2
   v=100 if abs(p)==1 else 175
   if abs(p)==1:v+=(q*7 if p>0 else(7-q)*7)+(4 if q==(0 if p>0 else 7)else 0)
   else:v+=6-abs(f-3)-abs(q-3)
   t+=v if p>0 else -v
 return t
def do(b,m,s):
 p=b[m[0][0]];b[m[0][0]]=0
 for j,v in m[1]:b[j]=0
 e=m[0][-1];b[e]=2*s if abs(p)==1 and((e//4==7)if s>0 else(e//4==0)) else p
 return p
def un(b,m,s,p):
 e=m[0][-1];b[e]=0;b[m[0][0]]=p
 for j,v in m[1]:b[j]=v
def key(m):
 v=sum(100 if abs(x)==1 else 175 for _,x in m[1])
 if m[0][-1]//4 in(0,7):v+=60
 return -v
class A(Exception):pass
def ng(b,s,d,a,be):
 N[0]+=1
 if N[0]>B:raise A
 k=(tuple(b),s);e=T.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
 ao=a;m=gn(b,s)
 if not m:return -9999
 if d==0:
  if not m[0][1]:return s*ev(b)
  v=s*ev(b)
  if v>=be:return v
  a=max(a,v)
  for x in m:
   p=do(b,x,s);v=-ng(b,-s,0,-be,-a);un(b,x,s,p)
   if v>=be:return v
   a=max(a,v)
  return a
 m.sort(key=key);bv=-99999
 for x in m:
  p=do(b,x,s);v=-ng(b,-s,d-1,-be,-a);un(b,x,s,p)
  if v>=be:
   if len(T)>200000:T.clear()
   T[k]=(d,v,1);return v
  if v>bv:bv=v
  a=max(a,v)
 if len(T)>200000:T.clear()
 T[k]=(d,bv,0 if bv>ao else 2)
 return bv
def best(pos,legal):
 b,s=pa(pos);m=gn(b,s)
 if len(m)==1:return[ms(m[0])]
 if {ms(x) for x in m}!={*legal}:return sorted(legal,key=len,reverse=True)
 N[0]=0;bm=m[0]
 try:
  for d in range(1,12):
   dm=bm;bv=-99999;a=-99999
   for x in sorted(m,key=key):
    p=do(b,x,s);v=-ng(b,-s,d-1,-99999,-a);un(b,x,s,p)
    if v>bv:bv=v;dm=x
    a=max(a,v)
   bm=dm
 except A:pass
 return [ms(bm)]+[ms(x) for x in m if x is not bm]
while True:
 g=P('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  ok=0
  for mv in best(g['position'],g['legal_moves']):
   try:g=P('/move',{'game':g['game'],'move':mv});ok=1;break
   except Exception:pass
  if not ok:g=P('/resign',{'game':g['game']})
