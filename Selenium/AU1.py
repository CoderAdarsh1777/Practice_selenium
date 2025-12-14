# class Calculator:
#     num = 100
    
#     def __init__(self, a, b):
#         self.a = a
#         self.b = b
#         print("Hello World")
    
#     def addition(self):
#         return self.a + self.b + Calculator.num

# cls = Calculator(2, 3)
# print(cls.addition())
# print(cls.a)

# obj = Calculator(5, 6)
# print(obj.addition())

"""
----- Read line -----

with open("demo.txt","r") as file:

    line = file.readline()
    count = 0
    while line != "":
        count += 1
        line = file.readline()
    if count > 0:
        print(f"Your file consist of {count} lines.")
    elif count <= 0:
        print("Your file is empty.")

with open("demo.txt","r") as file:
    line = file.read()

print(line)

ItemsInCart = 0

def add_to_cart(items_to_add):
    global ItemsInCart 

    if items_to_add < 0:
        raise Exception("Cannot add a negative number of items.")

    if ItemsInCart + items_to_add > 5:
        raise Exception("Cart limit exceeded.")

    ItemsInCart += items_to_add
    print(f"{items_to_add} items added. Total in cart: {ItemsInCart}")

try:
    add_to_cart(2)    
    add_to_cart(-1)   
except Exception as e:
    print(e)

"""
