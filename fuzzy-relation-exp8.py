def algebraic_sum(a,b):
  return (a+b)-a*b

def algebraic_pro(a,b):
  return a*b

def bound_sum(a,b):
  return min(1.0,a+b);

def bound_diff(a,b):
  return max(0.0,a-b)

A={}
B={}
xA=[]
xB=[]
#input A
n=int(input("Enter number of items in fuzzy set A: "))
for i in range(n):
  x=float(input(f"Enter x{i+1} value:"))
  a=float(input(f"Enter memebership value of A:"))
  xA.append(x)
  A[x]=a

#input B
m=int(input("Enter number of items in fuzzy set B: "))
for i in range(m):
  x=float(input(f"Enter x{i+1} value:"))
  b=float(input(f"Enter memebership value of B:"))
  xB.append(x)
  B[x]=b

#display
def displayResult(name,fuzzyset):
    print(f"\n{name} = {{", end=" ")
    for x, val in fuzzyset.items():
        print(f"{val:.3f}@{x}", end=" ")
    print("}")

#union steps
domain = set(A.keys()) | set(B.keys())
alg_sum={}
alg_pro={}
bounded_sum={}
bounded_diff={}

for x in domain:
  #for different domain
  a=A.get(x,0.0)
  b=B.get(x,0.0)
  alg_sum[x]=round(algebraic_sum(a,b),6)
  alg_pro[x]=round(algebraic_pro(a,b),6)
  bounded_sum[x]=round(bound_sum(a,b),6)
  bounded_diff[x]=round(bound_diff(a,b),6)

displayResult("Algebraic Sum (A ⊕ B)", alg_sum)
displayResult("Algebraic Product (A ⊗ B)", alg_pro)
displayResult("Bounded Sum (A ⊕b B)", bounded_sum)
displayResult("Bounded Difference (A ⊖b B)", bounded_diff)

