# Menyelesaikan Persamaan Kuadrat ax**2 + bx + c = 0
# Mengimpor Modul Cmath
import cmath

# Menginput Angka
a = int(input('Tulis a: '))
b = int(input('Tulis b: '))
c = int(input('Tulis c: '))

# Menghitung Diskriminan
d = (b**2) - (4*a*c)

# Menghitung x1 dan x2
x1 = (-b-cmath.sqrt(d))/(2*a)
x2 = (-b+cmath.sqrt(d))/(2*a)

#Menampilkan Hasil x1 dan x2
print('Hasil Persamaan Kuadrat adalah {0} dan {1}'.format(x1,x2))

# Menginput Nilai Variabel
x = input('Tuliskan nilai x: ')
y = input('Tuliskan nilai y: ')

# Membuat Variabel tukar dan Menukar nilai Variabel lain
tukar = x
x = y
y = tukar

#Menampilkan Nilai Variabel Setelah Ditukar
print('Nilai x Setelah Ditukar adalah: {}'.format(x))
print('Nilai y Setelah Ditukar adalah: {}'.format(y))

# Menampilkan Angka Acak antara 0 sampai 20

# Mengimpor Modul Random
import random

#Menampilkan Angka Acak
print(random.randint(0,20))

# Menginput Jarak dalam Satuan Kilometer
kilometer = float(input("Tuliskan Jarak dalam Kilometer: "))

# Nilai Faktor Konversi
faktor_konversi = 0.621371

# Menghitung Jarak dalam Satuan Mil
mil = kilometer * faktor_konversi

# Menginput Suhu dalam Derajat Celcius
celcius = float(input("Tuliskan Suhu dalam Celcius: "))

# Menghitung Suhu dalam Derajat Fahrenheit
fahrenheit = (celcius * 1.8) + 32

# Menginput Suhu dalam Derajat Celcius
celcius = float(input("Tuliskan Suhu dalam Celcius: "))

# Menghitung Suhu dalam Derajat Fahrenheit
fahrenheit = (celcius * 1.8) + 32

#Menampilkan Hasil Konversi Jarak
print('%0.2f Derajat Celcius sama dengan %0.2f Derajat Fahrenheit'%(celcius,fahrenheit))

#Menginput Angka
angka = float(input("Tulis Sebuah Angka: "))

#Menampilkan Kondisi Angka Positif
if angka > 0:
  print("Angka Positif")
#Menampilkan Kondisi Angka Nol   
elif angka == 0:
  print("Angka Nol")

#Menampilkan Kondisi Angka Negatif
else:
  print("Angka Negatif")