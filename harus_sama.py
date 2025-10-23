import random
import time

# Daftar kota dunia per huruf A-Z
kota_dunia = {
    'A': ['Athena', 'Amsterdam', 'Ankara', 'Auckland'],
    'B': ['Berlin', 'Bangkok', 'Barcelona', 'Beijing'],
    'C': ['Cairo', 'Chicago', 'Cape Town', 'Canberra'],
    'D': ['Dubai', 'Dublin', 'Dallas', 'Doha'],
    'E': ['Edinburgh', 'Essen', 'Eindhoven', 'El Paso'],
    'F': ['Florence', 'Frankfurt', 'Fukuoka', 'Fes'],
    'G': ['Geneva', 'Guangzhou', 'Glasgow', 'Genoa'],
    'H': ['Helsinki', 'Hanoi', 'Houston', 'Havana'],
    'I': ['Istanbul', 'Islamabad', 'Innsbruck', 'Irkutsk'],
    'J': ['Jakarta', 'Johannesburg', 'Jeddah', 'Jerusalem'],
    'K': ['Kediri', 'Kuala Lumpur', 'Kyoto', 'Karachi'],
    'L': ['London', 'Lisbon', 'Los Angeles', 'Lagos'],
    'M': ['Madrid', 'Manila', 'Melbourne', 'Milan'],
    'N': ['Nairobi', 'Naples', 'New York', 'Nice'],
    'O': ['Oslo', 'Ottawa', 'Orlando', 'Okinawa'],
    'P': ['Paris', 'Prague', 'Perth', 'Phuket'],
    'Q': ['Quito', 'Quebec', 'Qingdao'],
    'R': ['Rome', 'Riyadh', 'Rotterdam', 'Rabat'],
    'S': ['Seoul', 'Stockholm', 'Singapore', 'Sydney'],
    'T': ['Tokyo', 'Toronto', 'Taipei', 'Tallinn'],
    'U': ['Utrecht', 'Ulsan', 'Udaipur'],
    'V': ['Vienna', 'Valencia', 'Vancouver', 'Venice'],
    'W': ['Warsaw', 'Washington', 'Wellington', 'Wuhan'],
    'X': ['Xiamen', 'Xian', 'Xining'],
    'Y': ['Yokohama', 'Yogyakarta', 'Yaounde'],
    'Z': ['Zurich', 'Zagreb', 'Zamboanga']
}

# Daftar nama acak
nama_orang = [
    "Alice", "Brian", "Carlos", "Diana", "Ethan", "Fatima", "George", "Hannah",
    "Isaac", "Jackson", "Kelvin", "Laura", "Maria", "Nathan", "Olivia", "Paul",
    "Quincy", "Rina", "Samuel", "Thomas", "Umar", "Valeria", "William", "Xavier",
    "Yuki", "Zara"
]

# Fungsi untuk menentukan jumlah hari berdasarkan huruf awal
def huruf_ke_hari(huruf):
    abjad = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    posisi = abjad.index(huruf) + 1
    return posisi  # Misal huruf A = 1 hari, B = 2 hari, dst.

def main():
    print("🎮 Selamat datang di Game 'Harus Sama' 🌍")
    print("Petunjuk: Harus sama")
    input("Tekan Enter untuk mulai...")

    while True:
        nama = random.choice(nama_orang)
        huruf_awal = nama[0].upper()
        hari = huruf_ke_hari(huruf_awal)

        print("\n⏱️ Waktu tersisa: 60 detik")
        print(f"Tebak teka-teki berikut:\n{nama} mau ke mana dan berapa hari?\n")

        mulai = time.time()
        jawaban = ""

        try:
            jawaban = input("Jawabanmu (format: Kota, hari): ").strip()
        except EOFError:
            jawaban = ""

        waktu_habis = time.time() - mulai > 60

        if waktu_habis:
            print("\n⏰ Waktu habis!")
        else:
            try:
                kota_input, hari_input = [x.strip().capitalize() for x in jawaban.split(",")]
                hari_input = int(hari_input)
            except:
                print("⚠️ Format salah! Gunakan format: Kota, hari (contoh: Jakarta, 10)")
                lanjut = input("Lanjut? (ya/tidak): ").lower()
                if lanjut != "ya":
                    return
                else:
                    continue

            kota_benar = random.choice(kota_dunia[huruf_awal])
            kota_benar_bool = kota_input[0].upper() == huruf_awal
            hari_benar_bool = hari_input == hari

            if kota_benar_bool and hari_benar_bool:
                print("✅ Kota dan hari benar")
            elif kota_benar_bool and not hari_benar_bool:
                print("❌ Kota benar dan hari salah")
            elif not kota_benar_bool and hari_benar_bool:
                print("❌ Kota salah dan hari benar")
            else:
                print("❌ Kota dan hari salah")

        lanjut = input("Lanjut? (ya/tidak): ").lower()
        if lanjut != "ya":
            break

    print("\n🏁 Permainan selesai!")
    print("Terima kasih sudah bermain 😄")

if __name__ == "__main__":
    main()
