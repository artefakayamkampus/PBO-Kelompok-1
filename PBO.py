from abc import ABC, abstractmethod
from datetime import datetime, timedelta

# ==========================================
# 1. ABSTRACTION & ENKAPSULASI: Entitas Dasar
# ==========================================

class RuangLab:
    def __init__(self, kode_lab: str, nama_lab: str):
        self.__kode_lab = kode_lab
        self.__nama_lab = nama_lab
        self.__status_tersedia = True

    # Getter & Setter (Encapsulation)
    def get_kode(self): return self.__kode_lab
    def get_nama(self): return self.__nama_lab
    def is_tersedia(self): return self.__status_tersedia
    def set_status(self, status: bool): self.__status_tersedia = status


class AlatPraktikum:
    def __init__(self, id_alat: str, nama_alat: str, denda_per_hari: float):
        self.__id_alat = id_alat
        self.__nama_alat = nama_alat
        self.__denda_per_hari = denda_per_hari
        self.__status_tersedia = True

    # Getter & Setter
    def get_id(self): return self.__id_alat
    def get_nama(self): return self.__nama_alat
    def get_denda(self): return self.__denda_per_hari
    def is_tersedia(self): return self.__status_tersedia
    def set_status(self, status: bool): self.__status_tersedia = status


# ==========================================
# 2. INHERITANCE: Peminjam (User)
# ==========================================

class Peminjam(ABC):
    def __init__(self, nomor_induk: str, nama: str):
        self._nomor_induk = nomor_induk  # Protected
        self._nama = nama
        self._tipe = "Umum"

    @abstractmethod
    def get_maks_pinjam_hari(self) -> int:
        pass

    def get_nomor_induk(self): return self._nomor_induk
    def get_nama(self): return self._nama
    def get_tipe(self): return self._tipe


class Dosen(Peminjam):
    def __init__(self, nomor_induk: str, nama: str):
        super().__init__(nomor_induk, nama)
        self._tipe = "Dosen"

    def get_maks_pinjam_hari(self) -> int:
        return 14  # Jatah pinjam Dosen


class Mahasiswa(Peminjam):
    def __init__(self, nomor_induk: str, nama: str):
        super().__init__(nomor_induk, nama)
        self._tipe = "Mahasiswa"

    def get_maks_pinjam_hari(self) -> int:
        return 7   # Jatah pinjam Mahasiswa


# ==========================================
# 3. POLYMORPHISM & LOGIKA BISNIS
# ==========================================

class TransaksiPeminjaman:
    def __init__(self, id_transaksi: str, peminjam: Peminjam, alat: AlatPraktikum, ruang: RuangLab, tgl_pinjam: datetime):
        self.__id_transaksi = id_transaksi
        self.__peminjam = peminjam
        self.__alat = alat
        self.__ruang = ruang
        self.__tgl_pinjam = tgl_pinjam
        
        # Polimorfisme: memanggil fungsi sesuai tipe objek peminjam
        self.__tgl_tenggat = tgl_pinjam + timedelta(days=peminjam.get_maks_pinjam_hari())
        self.__tgl_kembali = None
        self.__total_denda = 0.0

    # Getter
    def get_id(self): return self.__id_transaksi
    def get_peminjam(self): return self.__peminjam
    def get_alat(self): return self.__alat
    def get_ruang(self): return self.__ruang
    def get_tgl_pinjam(self): return self.__tgl_pinjam
    def get_tgl_tenggat(self): return self.__tgl_tenggat
    def get_tgl_kembali(self): return self.__tgl_kembali
    def get_denda(self): return self.__total_denda

    def proses_pengembalian(self, tgl_kembali: datetime):
        self.__tgl_kembali = tgl_kembali
        if self.__tgl_kembali > self.__tgl_tenggat:
            hari_keterlambatan = (self.__tgl_kembali - self.__tgl_tenggat).days
            self.__total_denda = hari_keterlambatan * self.__alat.get_denda()
        else:
            self.__total_denda = 0.0


# ==========================================
# 4. MENU INTERAKTIF (CLI) & CONTROLLER
# ==========================================

class SistemLaboratorium:
    def __init__(self):
        # Seluruh property ini sekarang sudah masuk ke dalam class dengan benar
        self.daftar_lab = {}
        self.daftar_alat = {}
        self.daftar_peminjam = {}
        self.daftar_transaksi = {}
        self.__counter_transaksi = 100

    def data_seed(self):
        # Data awal otomatis untuk testing awal bimbingan/sidang
        self.daftar_lab["LAB01"] = RuangLab("LAB01", "Lab Komputer Lanjut")
        self.daftar_lab["LAB02"] = RuangLab("LAB02", "Lab Elektronika")
        
        self.daftar_alat["ALT01"] = AlatPraktikum("ALT01", "Oscilloscope", 20000)
        self.daftar_alat["ALT02"] = AlatPraktikum("ALT02", "IoT Starter Kit", 15000)
        
        self.daftar_peminjam["123"] = Dosen("123", "Dr. Budi Santoso")
        self.daftar_peminjam["456"] = Mahasiswa("456", "Fathir Hafidz")

    def cetak_garis(self):
        print("=" * 60)

    def menu_utama(self):
        self.data_seed()
        while True:
            self.cetak_garis()
            print("      SISTEM MANAJEMEN LABORATORIUM TERPADU (OOP)      ")
            self.cetak_garis()
            print("1. Tampilkan Status Lab & Alat")
            print("2. Daftarkan Peminjam Baru (Dosen/Mahasiswa)")
            print("3. Proses Peminjaman Alat & Ruang")
            print("4. Proses Pengembalian (Hitung Denda)")
            print("5. Keluar")
            self.cetak_garis()
            
            pilihan = input("Pilih menu (1-5): ")
            if pilihan == "1":
                self.tampilkan_status()
            elif pilihan == "2":
                self.tambah_peminjam()
            elif pilihan == "3":
                self.buat_peminjaman()
            elif pilihan == "4":
                self.buat_pengembalian()
            elif pilihan == "5":
                print("\nTerima kasih! Program selesai.")
                break
            else:
                print("Pilihan tidak valid!")

    def tampilkan_status(self):
        print("\n--- STATUS RUANG LAB ---")
        for lab in self.daftar_lab.values():
            status = "Tersedia" if lab.is_tersedia() else "Dipakai"
            print(f"[{lab.get_kode()}] {lab.get_nama()} -> Status: {status}")
            
        print("\n--- STATUS ALAT PRAKTIKUM ---")
        for alt in self.daftar_alat.values():
            status = "Tersedia" if alt.is_tersedia() else "Dipinjam"
            print(f"[{alt.get_id()}] {alt.get_nama()} (Denda: Rp{alt.get_denda()}/hari) -> Status: {status}")

    def tambah_peminjam(self):
        print("\n--- TAMBAH PEMINJAM BARU ---")
        ni = input("Masukkan Nomor Induk (NIDN/NIM): ")
        nama = input("Masukkan Nama: ")
        tipe = input("Tipe Peminjam (1. Dosen / 2. Mahasiswa): ")
        
        if tipe == "1":
            self.daftar_peminjam[ni] = Dosen(ni, nama)
            print(f"Dosen {nama} berhasil didaftarkan. Jatah pinjam: 14 hari.")
        elif tipe == "2":
            self.daftar_peminjam[ni] = Mahasiswa(ni, nama)
            print(f"Mahasiswa {nama} berhasil didaftarkan. Jatah pinjam: 7 hari.")
        else:
            print("Gagal! Tipe tidak valid.")

    def buat_peminjaman(self):
        print("\n--- PROSES PEMINJAMAN ---")
        ni = input("Masukkan Nomor Induk Peminjam: ")
        if ni not in self.daftar_peminjam:
            print("User tidak ditemukan!")
            return
            
        self.tampilkan_status()
        kode_lab = input("\nMasukkan Kode Lab yang ingin digunakan: ")
        id_alat = input("Masukkan ID Alat yang ingin dipinjam: ")
        
        if kode_lab in self.daftar_lab and id_alat in self.daftar_alat:
            lab = self.daftar_lab[kode_lab]
            alat = self.daftar_alat[id_alat]
            
            if lab.is_tersedia() and alat.is_tersedia():
                lab.set_status(False)
                alat.set_status(False)
                
                self.__counter_transaksi += 1
                id_tx = f"TX{self.__counter_transaksi}"
                
                tx = TransaksiPeminjaman(id_tx, self.daftar_peminjam[ni], alat, lab, datetime.now())
                self.daftar_transaksi[id_tx] = tx
                
                print(f"\nPeminjaman Berhasil!")
                print(f"ID Transaksi: {id_tx}")
                print(f"Tenggat Pengembalian: {tx.get_tgl_tenggat().strftime('%Y-%m-%d %H:%M')}")
            else:
                print("\nGagal! Lab atau Alat sedang digunakan/dipinjam.")
        else:
            print("\nKode Lab atau ID Alat tidak valid.")

    def buat_pengembalian(self):
        print("\n--- PROSES PENGEMBALIAN & HITUNG DENDA ---")
        id_tx = input("Masukkan ID Transaksi: ")
        
        if id_tx not in self.daftar_transaksi:
            print("ID Transaksi tidak ditemukan!")
            return
            
        tx = self.daftar_transaksi[id_tx]
        
        if tx.get_tgl_kembali() is not None:
            print("Transaksi ini sudah selesai (sudah dikembalikan)!")
            return
            
        print(f"Waktu Pinjam : {tx.get_tgl_pinjam().strftime('%Y-%m-%d')}")
        print(f"Waktu Tenggat: {tx.get_tgl_tenggat().strftime('%Y-%m-%d')}")
        
        pilihan_waktu = input("\nSimulasi terlambat? (y/n): ")
        if pilihan_waktu.lower() == 'y':
            hari_tambahan = int(input("Mau disimulasikan terlambat berapa hari? : "))
            tgl_kembali = tx.get_tgl_tenggat() + timedelta(days=hari_tambahan)
        else:
            tgl_kembali = datetime.now()
            
        tx.proses_pengembalian(tgl_kembali)
        
        tx.get_ruang().set_status(True)
        tx.get_alat().set_status(True)
        
        print(f"\n--- STRUK PENGEMBALIAN [{id_tx}] ---")
        print(f"Nama Peminjam    : {tx.get_peminjam().get_nama()} ({tx.get_peminjam().get_tipe()})")
        print(f"Alat Dikembalikan: {tx.get_alat().get_nama()}")
        print(f"Ruang Lab Bebas  : {tx.get_ruang().get_nama()}")
        print(f"Tanggal Kembali  : {tgl_kembali.strftime('%Y-%m-%d')}")
        print(f"Total Denda      : Rp{tx.get_denda():,}")
        print("Status Lab & Alat kini kembali TERSEDIA.")


# ==========================================
# RUNNING PROGRAM
# ==========================================
if __name__ == "__main__":
    sistem = SistemLaboratorium()
    sistem.menu_utama()