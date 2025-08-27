def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Xato: 0 ga bo'lib bo'lmaydi!"
    return a / b

print(" Oddiy kalkulyator")
print("Amallar: +  -  *  /")

a = float(input("1-sonni kiriting: "))
op = input("Amalni tanlang (+ - * /): ")
b = float(input("2-sonni kiriting: "))

if op == "+":
    print("Natija:", add(a, b))
elif op == "-":
    print("Natija:", sub(a, b))
elif op == "*":
    print("Natija:", mul(a, b))
elif op == "/":
    print("Natija:", div(a, b))
else:
    print("Noto'g'ri amal tanlandi!")
