# 1-misol
ism = input("Ismingizni kiritng: ")
print(f"Salom {ism}")

# 2-misol
tugilgan_yil = int(input("Tug'ilgan yilingizni kiriting: "))

hozirgi_yil = 2026

yosh = hozirgi_yil - tugilgan_yil

print("Sizning yoshingiz:", yosh)

# 3-misol
son = int(input("son kiritng: "))

if son % 2 == 0:
    print(f"Juft son")

else:
    print(f"Toq son")

# 4-misol
son1 = int(input("1-son kirit: "))
son2 = int(input("2-son kirit: "))
son3 = int(input("3-son kirit: "))

eng_katta = max(son1, son2, son3)

print("Eng katta son:", eng_katta)

# 5-misol
print("1 - Selsiy → Farengeyt")
print("2 - Farengeyt → Selsiy")

tanlov = int(input("Tanlovni kiriting (1 yoki 2): "))

if tanlov == 1:
    c = float(input("Selsiy gradusini kiriting: "))
    f = (c * 9/5) + 32
    print("Farengeyt:", f)
elif tanlov == 2:
    f = float(input("Farengeyt gradusini kiriting: "))
    c = (f - 32) * 5/9
    print("Selsiy:", c)
else:
    print("Noto‘g‘ri tanlov!")

