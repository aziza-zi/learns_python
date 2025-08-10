#menentukan bilangan ganjil dan genap
angka = int(input("tuliskan sebuah bilangan angka :"))

#jika habis di bagi nol, maka genap
if(angka%2)==0:
    print("{0} adalah bilangan genap".format(angka))
else:
    print("{0} adalah bilangan ganjil".format(angka))

    #meninputkan kalimat
    kalimat = input("tulislah sebuah kalimat: ")
    #memecah kalimat menjadi kata kata 
    kata =kalimat.split()
    #mengurutkan kata
    kata.sort()
    #menampilkan kata kata yang telah di urrutkan
    print("berikut urutan kata kata :")
    for urut in kata:
        print(urut)

   #menginput angka
angka = int(input("menampilkan tabel perkalian dari :"))

#menghitung 10 kali dari kisaran 1 sampai 10
for i in range(1,11): 
    
    #menampilkan tabel perkalian 
    print(angka,'x', i,'=', angka*i)