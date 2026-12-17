matn = "Javlon bek o'g'li"

# 1. Matnni ekranga chiqarish
print("Asl matn:", matn)

# 2. Belgilar sonini (uzunligini) aniqlash
print("Uzunligi:", len(matn))

# 3. Barcha harflarni katta yoki kichik qilish
print("Katta harflarda:", matn.upper())
print("Kichik harflarda:", matn.lower())

# 4. Matnni so'zlarga ajratish (ro'yxat ko'rinishida)
sozlar = matn.split()
print("So'zlar ro'yxati:", sozlar)

# 5. Matnni teskari o'girish
print("Teskari ko'rinishi:", matn[::-1])
