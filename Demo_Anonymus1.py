print("Enter the data ")

lst =[int(val) for val in input().split()]
print('-'*50)
print(lst)
print('-'*50)
res= list(filter(lambda n:n>0,lst))
print(res)
print("-"*20,"Negative Report",'-'*20)
nevres= list(filter(lambda n:n<0, lst))

print(nevres)