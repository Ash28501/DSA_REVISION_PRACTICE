# Reverse String (String to list not direct accesible):
s=("Python")
s=list(s)
j=len(s)-1
i=0
while(i<j):
    temp=s[i]
    s[i]=s[j]
    s[j]=temp
    i+=1
    j-=1

s=''.join(s)

print(s)

# Duplicate in String using Hashtable:
s="dhjhfjfjhfjjfhfk kff k"
s=list(s)
r={}
for item in s:
    if item in r:
        r[item]+=1
    else:
        r[item]=1
for item,count in r.items():
    if count >1:
        print({item:count})


# Check Anagram in list.
s="medical"
s1="decimal"
s=list(s)
s1=list(s1)
hash_table={}
for item in s:
    if item in hash_table:
        hash_table[item]+=1
    else:
         hash_table[item]=1

for item in s1:
    if item in hash_table:
        hash_table[item]-=1
        if (hash_table[item]<0):
            print("Not Anagram.")
            break
    else:
        print("Not Anagram.")

else:
    if all(value==0 for value in hash_table.values() ):
        print("It is an Anagram.")
    else:
        print("It is not an Anagram.")

# Permutation in String.
