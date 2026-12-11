# Korona Belirti Kontrolü - basit sürüm

print("=== Korona Belirti Kontrolü ===")

ates = float(input("Ateşiniz kaç derece? "))
yas = int(input("Yaşınız kaç? "))
gun = int(input("Belirtileriniz kaç gündür devam ediyor? "))
oksuruk = input("Öksürüğünüz var mı? (evet/hayır) ")
bas_agrisi = input("Baş ağrınız var mı? (evet/hayır) ")

if ates >= 39.5:
    print("Ateşiniz çok yüksek! Hemen hastaneye gidin veya 112'yi arayın.")

elif ates >= 38 and yas >= 65:
    print("Risk grubundasınız. Maskenizi takıp hastaneye başvurun.")

elif ates >= 38 and gun >= 3:
    print("Ateşiniz 3 gündür geçmiyor. Hastaneye başvurun.")

elif ates >= 38 and oksuruk == "evet":
    print("Ateş ve öksürük COVID belirtisi olabilir. Test için hastaneye başvurun.")

elif oksuruk == "evet" and gun >= 7:
    print("Öksürüğünüz 1 haftadır geçmiyor. Hastaneye başvurun.")

elif ates >= 38:
    print("Ateşiniz var. Evde dinlenin, 3 günü geçerse hastaneye gidin.")

elif oksuruk == "evet" or bas_agrisi == "evet":
    print("Hafif belirtileriniz var. Evde dinlenin ve takip edin.")

else:
    print("Şu an risk görünmüyor. Maske, mesafe ve hijyene dikkat edin.")

print(f"Ateşiniz : {ates}")
print("Bu uygulama tıbbi teşhis koymaz. Şüphe durumunda doktora başvurun.")