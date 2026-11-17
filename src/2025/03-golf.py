# 127
for x in open(a:=0):
 while x[1:]:y=len(x);x=str(n:=max(int(x[:j]+x[j+1:])for j in range(y)));a+=n*(y==3or(y==13)*1j)
print(a)

# 128
# for x in open(a:=0):
#  x=x[:-1]
#  while x[1:]:
#   y=len(x)
#   a+=int(x:=max(x[:j]+x[j+1:]for j in range(y)))*(y==3or(y==13)*1j)
# print(a)

# 129
# for*x,_ in open(a:=0):
#  while x[1:]:
#   y=len(x)
#   a+=int("".join(x:=max(x[:j]+x[j+1:]for j in range(y))))*(y==3or(y==13)*1j)
# print(a)

# 134 - EVANS REWRITTEN
# r=lambda t,s:s and(c:=max(t[:1-s or None]))+r(t[t.index(c)+1:],s-1)or""
# for*m,_ in open(a:=0):a+=int(r(m,2))+int(r(m,12))*1j
# print(a)

# 139
# def f(x,a=0):
#  y=len(x)
#  n=max(int(x[:j]+x[j+1:])for j in range(y))
#  return y==3and a+n or f(str(n),a+n*(y==13)*1j)
# print(sum(map(f,open(0))))

# 156
# def f(x,s):
#  y=len(x)
#  n=max(int(x[:j]+x[j+1:])for j in range(y))
#  return y-s and f(str(n),s)or n
# print(*map(sum,zip(*[(f(x,3),f(x,13))for x in open(0)])))

# 205
# f=[*open(0)]
# b=a=0
# for x in f:
#  while len(x)>2:
#   n,i=0,0
#   for j in range(len(x)):
#    l = int(x[:j]+x[j+1:])
#    if l>n:
#     n,i=l,j
#   x = x[:i]+x[i+1:]
#   if len(x)==2:a+=n
#   if len(x)==12:b+=n
# print(a,b)
