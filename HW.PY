try:
    a=int(input("ENTER AGE"))
    print("AGE:",a)
except:
    print("WRONG AGE")

if a%2==0:
    print("YOUR AGE IS EVEN")
else:
    print("YOUR AGE IS NOT EVEN")