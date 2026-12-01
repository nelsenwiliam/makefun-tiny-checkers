import json as J,os,urllib.request as R
U=os.environ['MAKEFUN_ENV_URL']
F='abcdefgh'
D={'b':1,'B':2,'w':-1,'W':-2}
def P(p,b):
 q=R.Request(U+p,data=J.dumps(b).encode(),headers={'content-type':'application/json'})
 try:
  with R.urlopen(q) as r:return J.load(r)
 except Exception as e:raise SystemExit(str(e))
SU=[[]for _ in range(64)];SD=[[]for _ in range(64)];JU=[[]for _ in range(64)];JD=[[]for _ in range(64)]
for s in range(64):
 r,f=divmod(s,8)
 if r<7:
  if f:SU[s].append(s+7)
  if f<7:SU[s].append(s+9)
  if f>1 and r<6:JU[s].append((s+7,s+14))
  if f<6 and r<6:JU[s].append((s+9,s+18))
 if r>0:
  if f<7:SD[s].append(s-7)
  if f:SD[s].append(s-9)
  if f<6 and r>1:JD[s].append((s-7,s-14))
  if f>1 and r>1:JD[s].append((s-9,s-18))
def C(b,i,p,t,s):
 r=[]
 for n,l in JU[i] if p==1 else JD[i] if p==-1 else JU[i]+JD[i]:
  if b[n]*s<0 and not b[l]:
   v=b[n];b[n]=0;b[i]=0
   if l>55 if s>0 else l<8:
    b[l]=2*s;r.append(t+(l,))
   else:
    b[l]=p;x=C(b,l,p,t+(l,),s);r+=x if x else[t+(l,)]
   b[i]=p;b[n]=v;b[l]=0
 return r
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:c+=C(b,i,p,(i,),s)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for t in SU[i] if p==1 else SD[i] if p==-1 else SU[i]+SD[i]:
    if not b[t]:m.append((i,t))
 return m
A=[0,1,3,6,10,15,21,0]
W=[0]*320
for s in range(64):
 r,f=divmod(s,8)
 v=100+A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))+(6 if r==0 and f in(2,6) else 3 if r==0 and f==4 else 0)
 k=140+2*(min(f,7-f)+min(r,7-r))-4
 W[192+s]=v;W[256+s]=k;W[64+s^56]=-v;W[s^56]=-k
def E(b):
 v=0;m=0;n=0
 for s,p in enumerate(b):
  if p:
   n+=1;v+=W[p*64+s+128];m+=(100 if abs(p)==1 else 140)*(1 if p>0 else -1)
 return v+m*(24-n)//96
def AP(b,m):
 u=[];p=b[m[0]];b[m[0]]=0;u.append((m[0],p))
 for a,c in zip(m,m[1:]):
  if abs(c-a)>9:
   q=(a+c)//2;u.append((q,b[q]));b[q]=0
 u.append((m[-1],0))
 b[m[-1]]=2*p if abs(p)==1 and(m[-1]>55 if p==1 else m[-1]<8)else p
 return u
def UN(b,u):
 for s,v in u:b[s]=v
N=0;BD=0;TT={}
class X(Exception):pass
def SC(m,b,s):
 q=b[m[0]];c=1 if len(m)>2 or abs(m[1]//8-m[0]//8)==2 else 0
 return c*1000+len(m)*100+(50 if abs(q)==1 and((q==1 and m[-1]>55)or(q==-1 and m[-1]<8))else 0)+(m[-1]//8 if s>0 else 7-m[-1]//8)
def Q(b,s,a,be,pl):
 global N;N+=1
 if N>BD:raise X
 v=s*E(b)
 if v>=be:return be
 if v>a:a=v
 if pl>24:return a
 m=G(b,s)
 if not m:return -10000+pl
 if not(len(m[0])>2 or abs(m[0][1]//8-m[0][0]//8)==2):return a
 m.sort(key=lambda z:-SC(z,b,s))
 for mv in m:
  u=AP(b,mv);w=-Q(b,-s,-be,-a,pl+1);UN(b,u)
  if w>a:a=w
  if a>=be:return be
 return a
def S(b,s,d,a,be,pl):
 global N;N+=1
 if N>BD:raise X
 if d<=0:return Q(b,s,a,be,0)
 k=(tuple(b),s);t=TT.get(k)
 if t and t[0]>=d:
  if t[3]==0:return t[1]
  if t[3]==1 and t[1]>=be:return t[1]
  if t[3]==2 and t[1]<=a:return t[1]
 m=G(b,s)
 if not m:return -10000+pl
 m.sort(key=lambda z:-SC(z,b,s))
 if t:
  try:
   m.remove(t[2]);m.insert(0,t[2])
  except ValueError:pass
 v=-99999;bm=m[0];ao=a
 for mv in m:
  u=AP(b,mv);w=-S(b,-s,d-1,-be,-a,pl+1);UN(b,u)
  if w>v:v=w;bm=mv
  if v>a:a=v
  if a>=be:break
 if abs(v)<9000:TT[k]=(d,v,bm,0 if v>ao and v<be else 1 if v>=be else 2)
 return v
def RT(b,s,ms):
 global N,BD
 if len(TT)>80000:TT.clear()
 N=0;best=ms[0]
 for d in range(1,14):
  try:
   ms.sort(key=lambda z:-SC(z,b,s))
   a=-99999;bv=-99999;bm=best
   for mv in ms:
    u=AP(b,mv);w=-S(b,-s,d-1,-99999,-a,1);UN(b,u)
    if w>bv:bv=w;bm=mv
    if w>a:a=w
   best=bm
  except X:break
 return best
def CH(po,legal,gn):
 global BD
 b=[0]*64;p=po.split()
 for i,ch in enumerate(p[0]):
  if ch!='.':
   r=i//4;f=(i%4)*2+r%2;b[r*8+f]=D[ch]
 s=1 if p[1]=='b' else -1
 ms=[]
 for m in legal:
  ms.append(tuple((int(m[i+1])-1)*8+ord(m[i])-97 for i in range(0,len(m),2)))
 if len(ms)==1:return legal[0]
 BD=24000 if sum(1 for x in b if x)<=12 else 12000
 if gn<9:BD=BD*3//2
 return ''.join(F[x%8]+str(x//8+1)for x in RT(b,s,ms))
while 1:
 g=P('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  g=P('/move',{'game':g['game'],'move':CH(g['position'],g['legal_moves'],g['game'])})
