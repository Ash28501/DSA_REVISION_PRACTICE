# Diagnol Matrix:
a=[[5,0,0,0,0],[0,4,0,0,0],[0,0,3,0,0],[0,0,0,2,0],[0,0,0,0,1]]
b=[0]*5
for i in range (0,5):
    for j in range (0,5):
        if(i==j):
            b[i]=a[i][j]
        
for i in range (0,5):
    for j in range (0,5):
        if(i==j):
             print(b[i],end='')

        else:
            print("0",end='')
   
    print("\n")


# Lower Triangular Matrix - Row:
a1=[[1,0,0,0,0],[1,2,0,0,0],[1,2,3,0,0],[1,2,3,4,0],[1,2,3,4,5]]
n=len(a1)
n=int(n*(n+1)/2)
# print(n)
b1=[0]*n
for i in range (0,5):
    for j in range(0,5):
        if(i>=j):
            b1[int(((i+1)*i)/2+(j))]=a1[i][j]

for i in range (0,5):
    for j in range(0,5):
        if(i>=j):
           print (b1[int(((i+1)*i)/2+(j))],end="")
        else:
            print("0",end="")
    print("\n")

# Lower Triangular Matrix - Column:
a2=[[1,0,0,0,0],[1,2,0,0,0],[1,2,3,0,0],[1,2,3,4,0],[1,2,3,4,5]]
n=len(a2)
n1=int(n*(n+1)/2)
# print(n)
b2=[0]*n1
for i in range (0,5):
    for j in range(0,5):
        if(i>=j):
            b2[int(n*(j)-((j-1)*j)/2+(i-j))]=a2[i][j]
            
# print(b2)    

for i in range (0,5):
    for j in range(0,5):
        if(i>=j):
           print (b2[int(n*(j)-((j-1)*j)/2+(i-j))],end="")
        else:
            print("0",end='')
    print("\n")

# Upper Triangular Matrix - Row/Column: Just Interchange the formula and swap i and j.

# Symmetric Matrix:

# Sparse Matrix Addition:
a=[[0,0,0,6,0,0],[0,7,0,0,0,0],[0,2,0,5,0,0],[0,0,0,0,0,0],[4,0,0,0,0,0]]
b=[[0,0,0,0,0,0],[0,3,0,0,5,0],[0,0,2,0,0,7],[0,0,0,9,0,0],[8,0,0,0,0,0]]
r=len(a)
c=len(a[0])
r1=len(b)
c1=len(b[0])
d={}
e={}
f={}
for i in range(0,r):
    for j in range(0,c):
        if a[i][j]!=0:
            d.update({(i,j):a[i][j]}) 

for i in range(0,r1):
    for j in range(0,c1):
        if b[i][j]!=0:
            e.update({(i,j):b[i][j]}) 
for key, value in d.items():
    f[key] = value

# Add values from e
for key, value in e.items():
    if key in f:
        f[key] += value
    else:
        f[key] = value
for key in sorted(f):
    print(key, f[key])


