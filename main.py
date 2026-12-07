import os,sys,json,urllib.request,urllib.error as UE
E=os.environ['MAKEFUN_ENV_URL']
def post(p,b):
 r=urllib.request.Request(E+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 try:return json.load(urllib.request.urlopen(r))
 except UE.HTTPError as e:sys.exit(e.read().decode())
I=10**9
def idx(f,r):return r*4+(f-(r&1))//2
def fr(i):r=i//4;return (i%4)*2+(r&1),r
def diag(i):
 f,r=fr(i);o=[]
 for df,dr in((-1,-1),(-1,1),(1,-1),(1,1)):
  nf,nr=f+df,r+dr
  if 0<=nf<8 and 0<=nr<8 and(nf+nr)%2==0:o.append(idx(nf,nr))
 return o
def ism(p,me):return p.lower()==me
def isk(p):return p in'BW'
def gen(b,me):
 caps=[]
 for i in range(32):
  if ism(b[i],me):caps+=capt(b,me,i,[i])
 if caps:return caps
 st=[]
 for i in range(32):
  if not ism(b[i],me):continue
  k=isk(b[i]);f,r=fr(i);fw=1 if me=='b' else-1
  for d in diag(i):
   if b[d]!='.':continue
   nf,nr=fr(d)
   if not k and(nr-r)*fw<=0:continue
   st.append(([i,d],[]))
 return st
def capt(b,me,i,path):
 k=isk(b[i]);f,r=fr(i);fw=1 if me=='b' else-1;out=[]
 for df,dr in((-1,-1),(-1,1),(1,-1),(1,1)):
  mf,mr=f+df,r+dr;lf,lr=f+2*df,r+2*dr
  if not(0<=lf<8 and 0<=lr<8 and(lf+lr)%2==0):continue
  mid=idx(mf,mr);land=idx(lf,lr)
  if b[mid]=='.'or b[mid].lower()==me:continue
  if b[land]!='.':continue
  if land in path:continue
  if not k and(lr-r)*fw<=0:continue
  crow=not k and(lr==7 if me=='b' else lr==0)
  nb=b[:];nb[i]='.';nb[mid]='.';nb[land]=b[i].upper()if crow else b[i]
  np=path+[land]
  if crow:out.append((np,[mid]))
  else:
   sub=capt(nb,me,land,np)
   if sub:
    for pth,c in sub:out.append((pth,c+[mid]))
   else:out.append((np,[mid]))
 return out
def apl(b,mv):
 pth,cp=mv;nb=b[:];p=b[pth[0]]
 for s in pth:nb[s]='.'
 nb[pth[-1]]=p
 for c in cp:nb[c]='.'
 return nb
def ev(b):
 sc=0
 for i in range(32):
  p=b[i]
  if p=='.':continue
  f,r=fr(i);me=1 if p in'bB'else-1;v=200 if p in'BW'else 100
  c=(2 if f in(3,4)else 0)+(1 if r in(3,4)else 0)
  sc+=(v+(r if p=='b'else 7-r)+c)*me
 return sc
def nm(b,me,d,a,bet):
 if d==0:return ev(b)*(1 if me=='b'else-1)
 mvs=gen(b,me)
 if not mvs:return-I+d*1000
 best=-I
 for mv in mvs:
  nb=apl(b,mv);nm2='w'if me=='b'else'b'
  v=-nm(nb,nm2,d-1,-bet,-a)
  if v>best:best=v
  if v>a:a=v
  if a>=bet:break
 return best
def cs(b,me,d=8):
 mvs=gen(b,me)
 if not mvs:return None
 bv=-I;bs=None
 for mv in mvs:
  nb=apl(b,mv);nm2='w'if me=='b'else'b'
  v=-nm(nb,nm2,d-1,-I,I)
  if v>bv:bv=v;bs=mv
 return bs
Fs='abcdefgh'
def mstr(pth):return''.join(Fs[f]+str(r+1)for f,r in(fr(i)for i in pth))
while 1:
 g=post('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  me='w'if g['colour']=='white'else'b'
  b=list(g['position'].split()[0])
  mv=cs(b,me)
  s=mstr(mv[0])if mv else g['legal_moves'][0]
  g=post('/move',{'game':g['game'],'move':s})
