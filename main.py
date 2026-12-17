matn = input("Matn kiriting: ")

unlilar = "aeiouo'A E I O U O'"
unlilar = "aeiouo'AEIOUO'"
undoshlar = "bcdfghjklmnpqrstvwxyz'BCDFGHJKLMNPQRSTVWXYZ'"

unli_soni = 0
undosh_soni = 0
raqam_soni = 0
bosh_joy_soni = 0

for belgi in matn:
    if belgi in unlilar:
        unli_soni += 1
    elif belgi in undoshlar:
        undosh_soni += 1
    elif belgi.isdigit():
        raqam_soni += 1
    elif belgi == " ":
        bosh_joy_soni += 1

print("Unli harflar soni:", unli_soni)
print("Undosh harflar soni:", undosh_soni)
print("Raqamlar soni:", raqam_soni)
print("Bo'sh joylar soni:", bosh_joy_soni)