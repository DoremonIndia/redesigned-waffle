print("Hello World")

def first_func(a,b):
    sum=a+b
    return sum

num1=int(input("Enter Number: "))
num2=int(input("Enter Number: "))
result=first_func(num1,num2)
print(f"Addition {result}")