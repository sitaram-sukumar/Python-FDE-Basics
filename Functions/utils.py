BATCH = "Some value"
def add(a,b):
    print (f"{a} + {b} = {a+b}")
    return a + b

j = add(4,2)
print(f"Name of entry point: {__name__}. Value of Sum= {j}")
