import random

# =====================================================================
# DATABASE KAMUS SEDERHANA (Bahasa Toraja)
# =====================================================================
KAMUS_TORAJA = {
    "MALE": "Pergi", "SULE": "Pulang", "MAKNASU": "Memasak",
    "WAI": "Air", "MANGIRUK": "Minum", "SUMALONG": "Jalan",
    "MALEKOMAI": "Mari", "MANGALLI": "Membeli", "MANUK": "Ayam",
    "UTAN": "Sayur", "TEDONG": "Kerbau", "BANUA": "Rumah",
    "TONDOK": "Kampung", "SALAMA": "Selamat", "MAELO": "Cantik"
}

class AplikasiGenetikaToraja:
    def __init__(self):
        # Enkapsulasi variabel global ke dalam properti objek (state)
        self.target_kata = ""
        self.populasi = []
        self.ukuran_populasi = 0
        self.fitness_scores = []
        self.probabilitas = []
        self.interval = []
        self.terpilih_seleksi = []
        self.anak_crossover = []
        self.anak_mutasi = []
        self.generasi_baru = []

    def hitung_fitness(self, individu, target):
        if len(individu) != len(target):
            return 0.0
        cocok = sum(1 for i, j in zip(individu, target) if i == j)
        return cocok / len(target)

    def menu_1_tampilkan_kamus(self):
        print("\n--- [Menu 1] Kamus Bahasa Toraja ---")
        for idx, (kata, arti) in enumerate(KAMUS_TORAJA.items(), 1):
            print(f"{idx}. {kata} ({arti})")

    def menu_2_cari_kata(self):
        print("\n--- [Menu 2] Cari Kata ---")
        cari = input("Masukkan kata dari kamus yang ingin dicari: ").upper()
        cari = cari.replace("'", "").replace("`", "")
        
        if cari in KAMUS_TORAJA:
            self.target_kata = cari
            print(f"Kata '{self.target_kata}' DITEMUKAN di kamus dan diset sebagai TARGET.")
            
            print("\n--- Input Populasi Awal ---")
            try:
                self.ukuran_populasi = int(input("Masukkan jumlah populasi (misal 5): "))
                self.populasi = []
                for i in range(self.ukuran_populasi):
                    ind = input(f"Masukkan Individu ke-{i+1} (panjang harus {len(self.target_kata)} huruf): ").upper()
                    while len(ind) != len(self.target_kata):
                        print(f"Error: Panjang harus {len(self.target_kata)} huruf!")
                        ind = input(f"Masukkan ulang Individu ke-{i+1}: ").upper()
                    self.populasi.append(ind)
                print("Populasi awal berhasil disimpan!")
            except ValueError:
                print("Input jumlah populasi harus angka!")
        else:
            print(f"Kata '{cari}' TIDAK ADA di database kamus!")

    def menu_3_jalankan_ag_otomatis(self):
        print("\n--- [Menu 3] Jalankan Algoritma Genetika (Otomatis) ---")
        if not self.populasi:
            print("Populasi kosong! Silakan set kata dan isi populasi di Menu 2 dahulu.")
            return

        target = self.target_kata
        panjang_target = len(target)
        generasi = 1
        maks_generasi = 2000
        
        pop_proses = self.populasi.copy()
        print(f"Memulai evolusi otomatis untuk mencari kata target: '{target}'\n")
        
        while generasi <= maks_generasi:
            # 1. Evaluasi Fitness
            fit_scores = [self.hitung_fitness(ind, target) for ind in pop_proses]
            skor_terbaik = max(fit_scores)
            rata_rata = sum(fit_scores) / len(fit_scores)
            
            # Cek apakah solusi sudah ditemukan (AKHIR GENERASI)
            if 1.0 in fit_scores:
                idx_solusi = fit_scores.index(1.0)
                print(f"\n... [PROSES SELESAI] ...")
                print(f">>> SOLUSI DITEMUKAN PADA GENERASI ke-{generasi}! <<<")
                print(f"Individu Akhir Terbaik: {pop_proses[idx_solusi]} | Fitness = 1.00")
                self.populasi = pop_proses.copy()  # Update populasi utama dengan hasil terbaik
                break
            
            # Hanya tampilkan AWAL GENERASI (Gen 1) dan TENGAH GENERASI (Kelipatan 100)
            if generasi == 1:
                print(f"[AWAL] Generasi {generasi} | Fitness Terbaik: {skor_terbaik:.2f} | Rata-rata: {rata_rata:.2f}")
            elif generasi % 100 == 0:
                print(f"[TENGAH] Generasi {generasi} | Fitness Terbaik: {skor_terbaik:.2f} | Rata-rata: {rata_rata:.2f}")
            
            # 2. Seleksi Roulette Wheel Otomatis
            total_fit = sum(fit_scores)
            if total_fit == 0:
                prob = [1 / len(pop_proses)] * len(pop_proses)
            else:
                prob = [f / total_fit for f in fit_scores]
                
            interval_kumulatif = []
            kumulatif = 0.0
            for p in prob:
                awal = kumulatif
                kumulatif += p
                interval_kumulatif.append((awal, kumulatif))
                
            induk_terpilih = []
            for _ in range(len(pop_proses)):
                r = random.random()
                for idx, (b_bawah, b_atas) in enumerate(interval_kumulatif):
                    if b_bawah <= r < b_atas:
                        induk_terpilih.append(pop_proses[idx])
                        break
            
            # 3. Crossover Otomatis
            anak_c = []
            for i in range(0, len(induk_terpilih) - 1, 2):
                p1, p2 = induk_terpilih[i], induk_terpilih[i+1]
                if random.random() < 0.85 and panjang_target > 1: # 85% peluang crossover
                    titik = random.randint(1, panjang_target - 1)
                    anak_c.extend([p1[:titik] + p2[titik:], p2[:titik] + p1[titik:]])
                else:
                    anak_c.extend([p1, p2])
            if len(induk_terpilih) % 2 != 0:
                anak_c.append(induk_terpilih[-1])
                
            # 4. Mutasi Otomatis
            anak_m = []
            for ind in anak_c:
                if random.random() < 0.15: # 15% peluang mutasi per kromosom
                    list_char = list(ind)
                    posisi = random.randint(0, panjang_target - 1)
                    huruf_baru = chr(random.randint(65, 90)) # Karakter acak A-Z
                    list_char[posisi] = huruf_baru
                    anak_m.append("".join(list_char))
                else:
                    anak_m.append(ind)
                    
            pop_proses = anak_m.copy()
            generasi += 1
        else:
            print(f"\n[AKHIR] Target tidak ditemukan setelah mencapai batas {maks_generasi} generasi.")

    def menu_4_tampilkan_populasi(self):
        print("\n--- [Menu 4] Tampilkan Populasi Awal ---")
        if not self.populasi:
            print("Populasi kosong! Silakan set kata dan isi populasi di Menu 2 dahulu.")
        else:
            for idx, ind in enumerate(self.populasi, 1):
                print(f"Individu {idx}: {ind}")

    def menu_5_hasil_fitness(self):
        print(f"\n--- [Menu 5] Hasil Nilai Fitness (Target: {self.target_kata}) ---")
        if not self.populasi:
            print("Populasi belum diinput! Masuk ke Menu 2 dahulu.")
        else:
            self.fitness_scores = [self.hitung_fitness(ind, self.target_kata) for ind in self.populasi]
            for idx, ind in enumerate(self.populasi, 1):
                print(f"Individu {idx}: {ind} | Fitness = {self.fitness_scores[idx-1]:.2f}")

    def menu_6_seleksi_roulette(self):
        print("\n--- [Menu 6] Seleksi Roulette Wheel ---")
        if not self.populasi:
            print("Populasi belum ada!")
            return
            
        self.fitness_scores = [self.hitung_fitness(ind, self.target_kata) for ind in self.populasi]
        total_fitness = sum(self.fitness_scores)
        
        if total_fitness == 0:
            self.probabilitas = [1 / self.ukuran_populasi] * self.ukuran_populasi
        else:
            self.probabilitas = [f / total_fitness for f in self.fitness_scores]
            
        self.interval = []
        kumulatif = 0.0
        print("\nTabel Interval Kumulatif Manual Anda:")
        for idx, p in enumerate(self.probabilitas):
            awal = kumulatif
            kumulatif += p
            self.interval.append((awal, kumulatif))
            print(f"Individu {idx+1} ({self.populasi[idx]}) -> Probabilitas: {p:.3f} | Interval: [{awal:.3f}, {kumulatif:.3f})")
            
        print("\n--- Masukkan Nilai Acak R Anda ---")
        self.terpilih_seleksi = []
        for i in range(self.ukuran_populasi):
            while True:
                try:
                    r = float(input(f"Masukkan nilai r ke-{i+1} (antara 0.0 sampai 1.0, misal 0.25): "))
                    if 0.0 <= r <= 1.0:
                        break
                    print("Nilai r harus di antara 0.0 dan 1.0!")
                except ValueError:
                    print("Harus berupa angka desimal!")
                    
            terpilih_idx = 0
            for idx, (b_bawah, b_atas) in enumerate(self.interval):
                if b_bawah <= r < b_atas:
                    terpilih_idx = idx
                    break
            self.terpilih_seleksi.append(self.populasi[terpilih_idx])
            print(f"-> r = {r} masuk ke interval Individu {terpilih_idx+1}. Terpilih: {self.populasi[terpilih_idx]}\n")
            
        print("Hasil Akhir Seleksi (Calon Induk):", self.terpilih_seleksi)

    def menu_7_crossover(self):
        print("\n--- [Menu 7] Proses Cross Over ---")
        if not self.terpilih_seleksi:
            print("Lakukan seleksi di Menu 6 terlebih dahulu!")
            return
            
        self.anak_crossover = []
        print(f"Induk yang tersedia dari Menu 6: {self.terpilih_seleksi}")
        
        idx_pasangan = 1
        for i in range(0, len(self.terpilih_seleksi) - 1, 2):
            p1 = self.terpilih_seleksi[i]
            p2 = self.terpilih_seleksi[i+1]
            print(f"\nPasangan {idx_pasangan}: {p1} x {p2}")
            
            status = input("Apakah terjadi crossover? (y/n): ").lower()
            if status == 'y':
                try:
                    titik = int(input(f"Masukkan titik potong (1 sampai {len(self.target_kata)-1}): "))
                    c1 = p1[:titik] + p2[titik:]
                    c2 = p2[:titik] + p1[titik:]
                    print(f"Hasil Crossover -> Anak: {c1} dan {c2}")
                except ValueError:
                    print("Input harus angka! Default tanpa crossover.")
                    c1, c2 = p1, p2
            else:
                c1, c2 = p1, p2
                print("Tidak terjadi crossover. Anak sama dengan induk.")
            
            self.anak_crossover.extend([c1, c2])
            idx_pasangan += 1
            
        if len(self.terpilih_seleksi) % 2 != 0:
            sisa_induk = self.terpilih_seleksi[-1]
            print(f"\nIndividu ganjil terakhir ({sisa_induk}) langsung lolos tanpa crossover.")
            self.anak_crossover.append(sisa_induk)
            
        print("\nHasil Keturunan Crossover:", self.anak_crossover)

    def menu_8_mutasi(self):
        print("\n--- [Menu 8] Proses Mutasi ---")
        if not self.anak_crossover:
            print("Lakukan crossover di Menu 7 terlebih dahulu!")
            return
            
        self.anak_mutasi = []
        for idx, ind in enumerate(self.anak_crossover):
            print(f"\nKromosom Anak ke-{idx+1}: {ind}")
            status = input("Apakah anak ini mengalami mutasi? (y/n): ").lower()
            if status == 'y':
                list_char = list(ind)
                try:
                    posisi = int(input(f"Masukkan posisi karakter yang mutasi (1 sampai {len(self.target_kata)}): "))
                    huruf_baru = input("Masukkan huruf pengganti (1 huruf kapital): ").upper()
                    
                    lama = list_char[posisi - 1]
                    list_char[posisi - 1] = huruf_baru
                    hasil = "".join(list_char)
                    print(f"Hasil Mutasi: {ind} -> posisi {posisi} ({lama}->{huruf_baru}) -> {hasil}")
                except (ValueError, IndexError):
                    print("Input salah atau posisi tidak valid! Tidak ada perubahan.")
                    hasil = ind
            else:
                hasil = ind
                print("Tidak mengalami mutasi.")
            self.anak_mutasi.append(hasil)
            
        print("\nHasil Setelah Fase Mutasi:", self.anak_mutasi)

    def menu_9_generasi_baru(self):
        print("\n--- [Menu 9] Evaluasi Populasi Generasi Baru ---")
        if not self.anak_mutasi:
            print("Proses mutasi di Menu 8 belum selesai!")
            return
            
        self.generasi_baru = self.anak_mutasi.copy()
        for idx, ind in enumerate(self.generasi_baru, 1):
            fit_baru = self.hitung_fitness(ind, self.target_kata)
            print(f"Individu Baru {idx}: {ind} | Fitness Baru = {fit_baru:.2f}")
            
        self.populasi = self.generasi_baru.copy()
        print("\n>> Populasi utama telah di-update dengan Generasi Baru!")


# =====================================================================
# MENU UTAMA PROGRAM (Looping Utama)
# =====================================================================
def main():
    app = AplikasiGenetikaToraja()
    
    menu_actions = {
        "1": app.menu_1_tampilkan_kamus,
        "2": app.menu_2_cari_kata,
        "3": app.menu_3_jalankan_ag_otomatis,
        "4": app.menu_4_tampilkan_populasi,
        "5": app.menu_5_hasil_fitness,
        "6": app.menu_6_seleksi_roulette,
        "7": app.menu_7_crossover,
        "8": app.menu_8_mutasi,
        "9": app.menu_9_generasi_baru,
    }
    
    while True:
        print("\n=== PROGRAM ALGORITMA GENETIKA ===")
        print("1. Tampilkan Kamus")
        print("2. Cari Kata")
        print("3. Jalankan Algoritma Genetika (Otomatis)")
        print("4. Tampilkan Populasi")
        print("5. Hasil Fitness")
        print("6. Seleksi Roulette")
        print("7. Cross Over")
        print("8. Mutasi")
        print("9. Generasi Baru")
        print("10. Keluar")
        
        pilihan = input("Pilih menu (1-10): ")
        
        if pilihan in menu_actions:
            menu_actions[pilihan]()
        elif pilihan == "10":
            print("Keluar dari program. Kurre sumanga'!")
            break
        else:
            print("Pilihan menu salah!")

if __name__ == "__main__":
    main()