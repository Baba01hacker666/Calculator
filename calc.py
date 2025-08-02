a = int(input("enter your number: "))
b= int(input("enter your 2nd number: "))
print("""
1 for +
2 for -
3 for ×
4 for ÷
""")
c= int(input("enter your choice:"))
if c == 1:
 print(f"{a}+{b}={a + b}")
if c == 2:
 print(f"{a}-{b}={a - b}")
if c ==3:
 print(f"{a}x{b}={a * b}")
if c==4:
 print(f"{a}/{b}={a / b}")
