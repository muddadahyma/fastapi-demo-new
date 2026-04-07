'''num=int(input('enter a number: '))
def factorial(n):
    if n==0 or n==1 else n*factorial(n-1)
print('factorial of',num,'is',n)

1)
a=int(input('enter a value: '))
b=int(input('enter b value: '))
c=a+b
print(c)

2)
a=int(input('enter a value: '))
b=int(input('enter b value: '))
if(a>b):
    print('a is big')
else:
    print('b is big')


3)
p=int(input('enter p value: '))
t=int(input('enter t value: '))
r=int(input('enter r value: '))
si=(p*t*r)/100
print(si)

4)
n=int(input('enter n value: '))
temp=n
add_sum=0
while temp!=0:
    k=temp%10
    add_sum+=k*k*k
    temp=temp//10
if add_sum==n:
    print('given number is armstrong number')
else:
    print('given number is not armstrong number')

5)
n=int(input('enter n value: '))
n1=0
n2=1
next_num=n2
count=1
while count<=n:
    print(next_num,end=" ")
    count+=1
    n1,n2=n2,next_num
    next_num=n1+n2
print()

6)
num=int(input('enter n value: '))
reversed_num=0
while num!=0:
    digit=num%10
    revesed_num=reversed_num*10+digit
    num//=10
print("reversed number:"+str(reversed_num))


'''

def reverse_string(s):
    return s[::-1]
  reverse_string('muddada')






















