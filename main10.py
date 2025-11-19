import os,time,random

a = random.randint(1,9)
b = random.randint(10,99)
c = random.randint(100,999)
while True:
    os.system("cls")

print('''selamat datang di math quiz
1. easy
2. medium
3. hard
pilih levelnya gan ''')


choice = int(input("pilih levelnya gan = "))
if choice == 1: 
    elif choice == 2:
    elif choice == 3:
    else:
        print("levelnya ga ada gan")
        time.sleep(2)
        continue    

    print(f"{a} + {b}")
    jawab = int(input("jawabannya? "))
    if jawab == a + b:
        os.system("cls")
        print("benar!")
        print(f"hasilnya adalah = {a + b}")
        break
    else:
        os.system("cls")
        print("salah!")
        print(f"hasilnya adalah = {a + b}")
        time.sleep(2)
    
        continue    

      