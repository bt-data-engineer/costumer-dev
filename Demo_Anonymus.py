def posval(n):
        if n >= 0:
            return True
        else:
            return False
		
print("Enter u r list")
lst=	[ int(val) for val in input().split()]
print('-'*50)
print(lst)
print('-'*50)
res=list(filter(posval, lst))
print(res)





