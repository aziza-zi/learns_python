nama = "nica,nasywa "
nisn = "7360"
alamat = "kotagajahmetro"
print("nama saya adalah",nama)
print("nisn saya adalah",nisn)
print("alamat saya adalah",alamat)


#Menginput Nilai Uh,Tugas, UTS, dan UAS
uh = float(input("Masukkan nilai Uh: "))
tugas = float(input("Masukkan nilai Tugas: "))
uts = float(input("Masukkan nilai UTS: "))
uas = float(input("Masukkan nilai UAS: "))
 
#Menghitung Nilai Akhir sesuai dengan Bobot
nilai = (0.10 * uh) + (0.15 * tugas) + (0.35 * uts) +  (0.50 * uas)

 
#Menentukan Grade Berdasarkan Nilai Akhir
if nilai > 80:
    grade = 'A'
elif nilai > 70:
    grade = 'B'
elif nilai > 60:
    grade = 'C'
elif nilai > 50:
    grade = 'D'
else:
    grade = 'E'
if nilai > 90:
    grade = 'coklat'
elif nilai > 75 :  
    grade = 'permen' 
else:
    grade = 'yah ga dapet apa apa'    


  
#Menentukan Status Kelulusan Berdasarkan Nilai Akhir
if nilai > 60:
    status = 'Lulus'
else:
    status = 'Tidak Lulus'
 
#Menampilkan Nilai Akhir, Grade, dan Status Kelulusan
print('data siswa: {}'.format(grade))
print('Nilai Akhir: %0.2f' % nilai)
print('Grade: {}'.format(grade))
print('Status: {}'.format(status))

#menambahkan riwerd
if nilai > 90:
    print("Selamat! Anda mendapatkan coklat 🍫")
elif nilai > 75:
    print("Selamat! Anda mendapatkan permen 🍬")
elif nilai > 70:
    print("Anda tidak mendapatkan reward :(")
else:
    print("Nilai terlalu rendah, tetap semangat belajar!")