# if else = jika dan lainnya
# if elif = jika dan jika yang lain
# else = lainnya


# pembuatan KTP (contoh)
umur = int(input("Masukkan umurnya"))
if umur > 122:
    print ("Tolonng siapkan kain kafan")
elif umur >= 17 or umur < 122:
    print("Dapat KTP")
else:
    print("Tidak dapat KTP")