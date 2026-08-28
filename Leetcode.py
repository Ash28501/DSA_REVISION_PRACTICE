from typing import List  

a="11"
b="1"
sum="0"
parity=0


if len(a)>len(b):
    b=b.zfill(len(a))
    sum=sum.zfill(len(a)+1)
    i=len(a)-1

else:
    a=a.zfill(len(b))
    sum=sum.zfill(len(b)+1)
    i=len(b)-1


a=list(a)
b=list(b)
sum=list(sum)
while(0<=i):
    if(a[i]=='0' and b[i]=='0'):
        if(parity==0):
            sum[i+1]='0'
        else:
            sum[i+1]='1'
            parity = 0 
        
    elif((a[i]=='1' and b[i]=='0')or (a[i]=='0' and b[i]=='1')):
        if (parity==0):
         sum[i+1]='1'
        else:
            sum[i+1]='0'
            parity=1
       
    else:
        if (parity==0):
            sum[i+1]='0'
            parity=1
            
        else:
            sum[i+1]='1'
            parity=1
    i-=1    
    
    if(parity==0):
            sum[0]='0'
    else:
            sum[0]='1'

print(sum)
         

        





        