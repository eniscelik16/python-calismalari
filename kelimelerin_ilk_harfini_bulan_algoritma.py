veri_al = input("Lütfen Parçalanacak Kelimeleri Yazınız : ")

for i in veri_al:
    print(i)

for i in veri_al.split():
    print(i)

for i in veri_al.split():
    print(i[0],end="")