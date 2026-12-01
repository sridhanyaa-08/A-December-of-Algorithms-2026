n=int(input("Enter a value:"))
l=list(map(int,input("Enter numbers:").split()))
c=int(input("Enter target number:"))
count=0
for i in range(n):
    for j in range(i+2,n):
        if l[i]+l[j]==c:
            count+=1
print(count)