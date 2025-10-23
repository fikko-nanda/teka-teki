import harus_sama
import keliling_dunia
import os

def main_menu():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("🎮 SELAMAT DATANG DI GAME EDUKASI 🌍")
        print("====================================")
        print("1. Soal 1 - Harus Sama")
        print("2. Soal 2 - Keliling Dunia")
        print("3. Keluar")
        pilihan = input("\nPilih nomor: ")

        if pilihan == "1":
            harus_sama.main()
        elif pilihan == "2":
            keliling_dunia.main()
        elif pilihan == "3":
            print("👋 Terima kasih sudah bermain! Sampai jumpa.")
            break
        else:
            print("Pilihan tidak valid!")
            input("Tekan Enter untuk lanjut...")

if __name__ == "__main__":
    main_menu()
