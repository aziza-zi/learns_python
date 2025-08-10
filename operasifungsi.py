import sympy as sp

# Definisikan variabel simbolik
x = sp.symbols('x')

# Definisikan fungsi f(x) dan g(x)
f = x**2 + 2*x + 1
g = x - 3

# Operasi aljabar
penjumlahan = f + g
pengurangan = f - g
perkalian = f * g  
pembagian = sp.simplify(f / g)  # Disederhanakan
komposisi_fg = f.subs(x, g)     # f(g(x))
komposisi_gf = g.subs(x, f)     # g(f(x))

# Tampilkan hasil
print("f(x) =", f)
print("g(x) =", g)
print("\nPenjumlahan (f + g)(x) =", penjumlahan)
print("Pengurangan (f - g)(x) =", pengurangan)
print("Perkalian (f * g)(x) =", perkalian)
print("Pembagian (f / g)(x) =", pembagian)
print("Komposisi f(g(x)) =", komposisi_fg)
print("Komposisi g(f(x)) =", komposisi_gf)
