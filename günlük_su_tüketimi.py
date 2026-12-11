
def su_hesapla(kilo):
    e_hesapla = kilo*0.04
    k_hesapla = kilo*0.03

    cinsiyet = input("Lütfen Cinsiyetinizi giriniz : (Kadın/Erkek) ").lower()

    if cinsiyet == "erkek":
        print("-"*25)
        print("Cinsiyetiniz :",cinsiyet)
        print(e_hesapla,"Litre Su İçmelisiniz...")
        print("-"*25)

    elif not cinsiyet:
        print("Lütfen cinsiyetinizi belirtin.")

    elif cinsiyet == "kadın":
        print("-"*25)
        print("Cinsiyetiniz :",cinsiyet)
        print(k_hesapla,"Litre Su İçmelisiniz...")
        print("-"*25)


kilo_al = int(input("Lütfen Kilonuzu Giriniz :"))

su_hesapla(kilo_al)