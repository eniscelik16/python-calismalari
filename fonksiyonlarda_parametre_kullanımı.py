def kullanıcı_bilgileri(ad,soyad,yaş,meslek):

    print(f"Adınız:{ad}\nSoyadınız:{soyad}\nYaşınız:{yaş}\nMesleğiniz:{meslek}")
    print("*"*25)


kullanıcı_bilgileri("Enis","Çelik",23,"Bilgisayar Mühendisi")

adınız = input("Lütfen adınızı yazınız:")
soyad = input("Lütfen soyadınızı yazınız:")
yaş = input("Lütfen yaşınızı yazınız:")
meslek = input("Lütfen mesleğinizi yazınız:")

kullanıcı_bilgileri(adınız,soyad,yaş,meslek)