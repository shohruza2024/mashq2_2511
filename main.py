#1-misol
matn = input("Matn kiriting: ")

for index, harf in enumerate(matn, start=1):
    print(f"{index}-harf: {harf}*{harf}*")


#2-misol
ism = input("Ismingizni kiriting: ")

if len(ism) <= 2:
    print("Ism juda qisqa, o'rtada hech nima qolmadi!")
else:
    ortasi = ism[1:-1]
    print(f"Faqat o'rtadagi harflar: {ortasi}")


#3-misol
soz = "Python"

for harf in soz:
    print(harf)

#4-misol
my_tuple = ("a", "b", "c", "d")

birinchi = my_tuple[0]
ikkinchi = my_tuple[1]
uchinchi = my_tuple[2]

print(f"1-chi: {birinchi}")
print(f"2-chi: {ikkinchi}")
print(f"3-chi: {uchinchi}")

natija = (my_tuple[0], my_tuple[1], my_tuple[2], my_tuple[3])
print(natija)    
