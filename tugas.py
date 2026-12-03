Uang = int(input("Masukkan Uang Anda: "))
print(f"Uang Anda: {Uang}")
Nasi_Goreng = 15000
Mie_Goreng = 12000
print(f"1. Harga Nasi Goreng: {Nasi_Goreng}")
print(f"2. Harga Mie Goreng: {Mie_Goreng}")
print("0. Keluar")
pilihan = -1
while pilihan != 0:
    pilihan = int(input("Masukkan Pilihan: "))
    
    if pilihan == 1:
        if Uang > Nasi_Goreng :
            Uang -= Nasi_Goreng 
            print(f"Uang Anda Sekarang: {Uang}")
            print("Terima kasih, Selamat menikmati")
        else:
            print("Uang Anda Tidak Cukup")
    elif pilihan == 2:
        if Uang > Mie_Goreng :
            Uang -= Mie_Goreng 
            print(f"Uang Anda Sekarang: {Uang}")
            print("Terima kasih, Selamat menikmati")
        else:
            print("Uang Anda Tidak Cukup")
            

# Uang = int(input("Masukkan Uang Anda: "))
# print(f"Uang Anda: {Uang}")
# Nasi_Goreng = 15000
# Mie_Goreng = 12000
# print(f"Harga Nasi Goreng: {Nasi_Goreng}")
# print(f"Harga Mie Goreng: {Mie_Goreng}")
# pilihan = input("Masukkan Pilihan (Nasi Goreng/Mie Goreng): ")
# jumlah = int(input("Masukkan Jumlah Pesanan: "))
# if pilihan == "Nasi Goreng":
#     if Uang > Nasi_Goreng * jumlah:
#         Uang -= Nasi_Goreng * jumlah
#         print(f"Uang Anda Sekarang: {Uang}")
#         print("Terima kasih, Selamat menikmati")
#     else:
#         print("Uang Anda Tidak Cukup")
# elif pilihan == "Mie Goreng":
#     if Uang > Mie_Goreng * jumlah:
#         Uang -= Mie_Goreng * jumlah
#         print(f"Uang Anda Sekarang: {Uang}")
#         print("Terima kasih, Selamat menikmati")
#     else:
#         print("Uang Anda Tidak Cukup")