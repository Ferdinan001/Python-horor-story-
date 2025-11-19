# tebak angka

# import random dan os dan time
# buat variabel isinya random dari 1 sampe 10
# looping dimulai
#  buat variabel input integer tebak
#  jika tebakan di bawah var random maka
#  outputnya tabakan terlalu rendah
#  jika tebakan di atas var random maka
#  outputnya tebakan terlalu tinggi
#  jika tebakan sama dengan var random maka
#  outputnya tertebak! angkanya var random

import random, os, time
angka_random = random.randint(1, 10)
tebakan = 0
while tebakan != angka_random:
    tebakan = int(input("coba tebak (dari 1-10):"))
    if tebakan < angka_random:
        print("Tebakannya kerendahan ganteng")
    elif tebakan > angka_random:
        print("Tebakannya ketinggian ganteng")
    else:
        print("Omaga angkanya ketebak banget", angka_random)
    time.sleep(2)
    os.system("cls")
print("jir selesai :D")
