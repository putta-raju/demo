l=[4,5,10,9,6,7,0,3,2,1]
target=10
result=[]
for i in range(len(l)):
    for j in range(i+1,len(l)):
        for k in range(j+1,len(l)):
            if l[i]+l[j]+l[k]==target:
                result.append([l[i],l[j],l[k]])
print(result)    