db_ka = "admin"
db_ps = 1234

while True:

    kullanıcı_adı = input("Lütfen Kullanıcı Adını Giriniz : ")
    kullanıcı_ps = int(input("Lütfen Şifrenizi Giriniz : "))

    if db_ka == kullanıcı_adı and db_ps == kullanıcı_ps:
        print("Hoşgeldiniz :",kullanıcı_adı)
        break
    elif db_ka != kullanıcı_adı and db_ps == kullanıcı_ps:
        print("Kullanıcı Adınız Hatalı!")
    elif db_ka == kullanıcı_adı and db_ps != kullanıcı_ps:
            print("Şifreniz Hatalı!")
            print("Şifre değiştirilsin mi? E/H")
            cevap = input()
            if cevap == "E":
                 print("Şifreniz değiştiriliyor...")
                 yeni_sifre = int(input("Lütfen Yeni Şifrenizi Yazınız :"))
                 db_ps = yeni_sifre
    else:
         print("Kullanıcı adı ve şifre hatalı...")