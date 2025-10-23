import random
import threading
import time

negara_dict = {
    "A": ["Argentina", "Australia", "Austria", "Amerika Serikat"],
    "B": ["Brasil", "Belgia", "Bulgaria"],
    "C": ["Cina", "Cile"],
    "D": ["Denmark", "Djibouti"],
    "E": ["Estonia", "Etiopia"],
    "F": ["Francis", "Finlandia"],
    "G": ["Ghana"],
    "H": ["Hongaria", "Honduras"],
    "I": ["India", "Indonesia", "Italia"],
    "J": ["Jepang", "Jordania", "Jerman"],
    "K": ["Kenya", "Kazakstan", "Kanada"],
    "L": ["Laos", "Lebanon"],
    "M": ["Meksiko", "Malaysia", "Maroko"],
    "N": ["Norwegia", "Nepal"],
    "O": ["Oman"],
    "P": ["Polandia", "Philipina", "Portugal"],
    "Q": ["Qatar"],
    "R": ["Rusia", "Rumania", "Republik Dominika"],
    "S": ["Spanyol", "Swedia"],
    "T": ["Thailand", "Turki"],
    "U": ["Uganda", "Ukraina"],
    "V": ["Vietnam", "Venezuela"],
    "W": ["Wakanda", "Washington"],
    "X": ["Xanadu", "Xochimilco"],
    "Y": ["Yaman"],
    "Z": ["Zambia", "Zimbabwe"]
}

def input_int(prompt):
    while True:
        try:
            v = int(input(prompt))
            if v < 1:
                print("Masukkan angka >= 1.")
                continue
            return v
        except ValueError:
            print("Masukkan angka yang benar!")

def yes_answer(s):
    return s.strip().lower() in ("y", "ya", "yes")

# Fungsi input dengan batas waktu tanpa ganggu input user
def input_dengan_timer(prompt, timeout=60):
    print(f"{prompt} (waktu menjawab: {timeout} detik)")
    hasil = [None]

    def tunggu_input():
        hasil[0] = input(">> ").strip()

    thread = threading.Thread(target=tunggu_input)
    thread.daemon = True
    thread.start()

    start = time.time()
    while time.time() - start < timeout:
        if hasil[0] is not None:
            return hasil[0]
        time.sleep(0.1)

    print("\n⏰ Waktu habis!")
    return None

def main():
    print("=== Selamat Datang di Game Keliling Dunia ===")
    print("CLUE : MAJU TERUS PANTANG MUNDUR")
    abjad_list = sorted(negara_dict.keys())

    while True:
        hari = input_int("Mau berapa hari? ")

        start_index = random.randint(0, len(abjad_list) - 1)
        perjalanan = []
        for i in range(hari):
            abjad = abjad_list[(start_index + i) % len(abjad_list)]
            nama = random.choice(negara_dict[abjad])
            perjalanan.append((abjad, nama))

        if hari == 1:
            print("(Hari ke-1 disembunyikan untuk ditebak.)")
        else:
            for i in range(hari - 1):
                print(f"Hari ke-{i+1} kita ke {perjalanan[i][1]}")

        abjad_terakhir = perjalanan[-1][0]
        nama_sebenarnya = perjalanan[-1][1]

        tebakan = input_dengan_timer(f"Hari terakhir (hari ke-{hari}) kita kemana?")

        if tebakan is None:
            print(f"")
        elif tebakan and tebakan[0].upper() == abjad_terakhir:
            print("Betul sekali! 🎉")
        else:
            print(f"Salah")

        lanjut = input("Mau lanjut main? (ya/tidak): ")
        if not yes_answer(lanjut):
            print("Terima kasih sudah bermain! Sampai jumpa.")
            break

if __name__ == "__main__":
    main()
