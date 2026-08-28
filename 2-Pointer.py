# -ve Left and +ve Right
def Pointer2():
  
    a=[-6,3,-8,10,5,-7,9,12,-4,2]
    l=0
    h=len(a)-1
    while (l<h):
        if (a[l]>-1 and a[h]<0):
            temp=a[l]
            a[l]=a[h]
            a[h]=temp
            l+=1
            h-=1
        elif(a[l]<0 and a[h]<0):
            l+=1
        elif(a[l]>0 and a[h]>0):
            h-=1
        else:

            l+=1
            h-=1

    print(a)

Pointer2()

#


