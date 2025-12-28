a=int(input("enter the 1st number:"))
b=int(input("enter the 2nd number:"))
c=int(input("enter the 3rd number:"))
if a>=b and a>=c:
    max_num=a 
elif b>=a and b>=c :
    max_num=b
else:
    max_num=c
if a<=b and a<=c:
    min_num=a 
elif b<=a and b<=c:
    min_num=b
else:
    min_num=c

print("maximum:",max_num)
print("minimum:",min_num)



