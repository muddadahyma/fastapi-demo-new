def factorial():
    n=int(input("enter n: "))
    product=1
    for i in range(1,n+1):
        product=product*i
    print("factorial: ",product)
factroial()
