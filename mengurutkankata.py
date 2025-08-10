#menginput kalimat
kalimat = input("tulis sebuah kalimat=")

#memecah kalimat menjadi kata kata
kata = kalimat.split()

#mengurutkan kata kata 
kata.sort()

#menampilkan kata kata yang telah di urutkan
print("berikut urutan kata kata:")
for urut in kata:
    print(urut)
