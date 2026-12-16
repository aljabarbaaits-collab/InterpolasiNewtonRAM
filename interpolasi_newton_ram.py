"""
Project Metode Numerik
Interpolasi Newton Beda Terbagi
Kasus: Estimasi penggunaan RAM berdasarkan jumlah aplikasi berjalan.

Data merupakan simulasi buatan untuk keperluan tugas, bukan hasil pengukuran
langsung dari perangkat tertentu.
"""

x = [2, 5, 9, 14, 20]                  # jumlah aplikasi
y = [820, 1090, 1510, 2180, 3100]     # penggunaan RAM (MB)
x_cari = 12

def newton_divided_differences(x, y):
    n = len(x)
    tabel = [[0.0 for _ in range(n)] for _ in range(n)]

    for i in range(n):
        tabel[i][0] = float(y[i])

    for j in range(1, n):
        for i in range(n - j):
            tabel[i][j] = (
                tabel[i + 1][j - 1] - tabel[i][j - 1]
            ) / (x[i + j] - x[i])

    return tabel

def interpolasi_newton(x, tabel, nilai_x):
    n = len(x)
    hasil = tabel[0][0]
    perkalian = 1.0

    for j in range(1, n):
        perkalian *= (nilai_x - x[j - 1])
        hasil += tabel[0][j] * perkalian

    return hasil

if __name__ == "__main__":
    if len(set(x)) != len(x):
        raise ValueError("Setiap nilai x harus berbeda.")

    tabel = newton_divided_differences(x, y)

    print("TABEL BEDA TERBAGI NEWTON")
    print("-" * 78)
    print(f"{'x':>8} {'Orde 0':>14} {'Orde 1':>14} {'Orde 2':>14} "
          f"{'Orde 3':>14} {'Orde 4':>14}")
    for i in range(len(x)):
        baris = [f"{x[i]:8.3f}"]
        for j in range(len(x)):
            if i + j < len(x):
                baris.append(f"{tabel[i][j]:14.6f}")
            else:
                baris.append(f"{'':>14}")
        print(" ".join(baris))

    hasil = interpolasi_newton(x, tabel, x_cari)

    print("\nKoefisien polinom Newton:")
    for i in range(len(x)):
        print(f"c{i} = {tabel[0][i]:.6f}")

    print(f"\nEstimasi penggunaan RAM untuk {x_cari} aplikasi:")
    print(f"P({x_cari}) = {hasil:.6f} MB")
