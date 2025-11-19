print("Once upon a time at XII PPLG 1...")
print("Kamu melihat sebuah gitar tua di sudut ruangan.")
print("1. Mainkan gitar")
print("2. Tinggalkan gitar")

choice = input("Pilih (1/2): ")

if choice == "1":
    print("\nJRENG JRENG JRENG... Suara gitar bergema...")
    print("Tiba-tiba muncul sosok hitam tinggi dari belakangmu!")
    print("1. Sleding (lari ke samping)")
    print("2. Lawan (hadapi)")

    choice2 = input("Pilih (1/2): ")
    
    if choice2 == "1":
        print("\nSosok hitam itu ternyata Mathew!")
        print("Sekarang dia ingin menciummu!")
        print("1. Cium balik")
        print("2. Tendang")

        choice3 = input("Pilih (1/2): ")
        if choice3 == "1":
            print("\nMathew tersenyum dan menghilang begitu saja...")
            print("Kamu selamat, tapi jantungmu masih berdegup kencang. The end.")
        elif choice3 == "2":
            print("\nKamu menendangnya! Mathew jatuh tersungkur dan menghilang.")
            print("Selamat! Kamu berhasil keluar dari kejadian aneh ini. The end.")
        else:
            print("\nPilihan tidak valid. Hantu itu menatapmu tajam. The end.")

    elif choice2 == "2":
        print("\nKamu menghadapi sosok hitam itu dengan berani.")
        print("Sosok itu menjerit dan tiba-tiba menghilang...")
        print("Kamu selamat, tapi tubuhmu gemetar kedinginan. The end.")
    else:
        print("\nPilihan tidak valid. Sosok hitam itu menyerangmu! The end.")

elif choice == "2":
    print("\nKamu meninggalkan gitar dan berjalan ke depan kelas.")
    print("Tiba-tiba ada sosok putih pendek yang muncul dari depan...")
    print("1. Lari")
    print("2. Hadapi")

    choice2 = input("Pilih (1/2): ")
    if choice2 == "1":
        print("\nKamu berlari secepat mungkin dan sosok itu menghilang.")
        print("Selamat! Tapi malam itu takkan pernah terlupakan. The end.")
    elif choice2 == "2":
        print("\nKamu menghadapi sosok putih itu, tapi dia tersenyum misterius...")
        print("Dan kemudian menghilang begitu saja. The end.")
    else:
        print("\nPilihan tidak valid. Sosok itu mendekat! The end.")

else:
    print("\nPilihan tidak valid. Ruangan menjadi gelap dan kamu mendengar suara-suara aneh. The end.")
