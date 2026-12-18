import math,os
R=range(2,38)
def F(n):
 if n<2:return[]
 for p in R:
  if n%p<1:return[p]+F(n//p)
 d=n-1;s=0
 while~d&1:d>>=1;s+=1
 for a in R:
  x=pow(a,d,n)
  if x%(n-1)<2:continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:break
 else:return[n]
 g=lambda v:(v*v+c)%n
 for c in range(99):
  x=y=c+1;d=1
  while d<2:
   x=g(x);y=g(g(y));d=math.gcd(x-y,n)
  if d<n:return F(d)+F(n//d)
i=os.listdir('/input')[0]
a=open('/input/'+i).read().split()[1:]
open('/output/'+i[:-3]+'.out','w').write('\n'.join(str(math.prod((p**-~l.count(p)-1)//(p-1)for p in set(l:=F(int(x)))))for x in a))
