import math,os
def F(n):
 for p in range(2,38):
  if n%p<1:return[p]if n==p else[p]+F(n//p)
 d=n-1;s=0
 while~d&1:d>>=1;s+=1
 for a in range(2,38):
  x=pow(a,d,n)
  if x%(n-1)<2:continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:break
 else:return[n]
 for c in range(1,99):
  x=y=c+1;d=1
  while d<2:
   x=(x*x+c)%n;y=(y*y+c)%n;y=(y*y+c)%n;d=math.gcd(x-y,n)
  if d<n:return F(d)+F(n//d)
i=os.listdir('/input')[0]
a=open('/input/'+i).read().split()[1:]
open('/output/'+i[:-3]+'.out','w').write('\n'.join(str(math.prod((p**-~l.count(p)-1)//(p-1)for p in set(l:=F(int(x)))))for x in a))
