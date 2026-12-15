from dataclasses import dataclass

@dataclass
class penumpang:
    nama_penumpang : str
    keberangkatan : str 
    tujuan : str

@dataclass
class jadwal:
    tanggal :int
    bulan :int 
    tahun : int 
    jam :int 
    menit :int
    

@dataclass
class tiket:
    harga : int
    diskon : float
    totalbayar :int 
    gate : int 
    nomor_kursi : int 

@dataclass
class pesawat:
    nama_pesawat : str
    tamu : penumpang 
    boardingpass :tiket
    takeoff : jadwal 
    tiba : jadwal 

max_kursi = 50 
kursi_tersedia = [0] * (max_kursi + 1)
stok_tiket = max_kursi


def kabisat(tahun:int)-> bool:
    hasil = False
    if tahun % 400 == 0:
        hasil = True
    else:
        if tahun % 4 == 0:
            if tahun % 100 != 0:
                hasil = True
            else:
                hasil = False
        else:
            hasil = False
    return hasil
        

def harian(bulan: int, tahun: int)-> int:
    hari = 30
    if bulan == 1 or bulan == 3 or bulan == 5 or bulan == 7 or bulan == 8 or bulan == 10 or bulan == 12:
        hari = 31
    else:
        if bulan == 4 or bulan == 6 or bulan == 9 or bulan == 11:
            hari = 30 
        else:
            if bulan == 2:
                if kabisat(tahun):
                    hari = 29
                else:
                    hari = 28
            else:
                hari = 30 
    return hari


def nextday(tanggal:int, bulan:int , tahun:int ):
    batas_hari = harian(bulan, tahun )
    tanggal = tanggal + 1

    if tanggal > batas_hari:
        tanggal = 1
        bulan = bulan + 1
        if bulan > 12: 
            bulan = 1 
            tahun = tahun + 1
        else:
            tahun = tahun 
    else:
        tanggal = tanggal 
    return tanggal, bulan, tahun 


def nextmenit(waktu_awal:jadwal , tam_h:int , tam_m:int ):
    menit = waktu_awal.menit + tam_m
    jam = waktu_awal.jam + tam_h
    tanggal = waktu_awal.tanggal
    bulan = waktu_awal.bulan 
    tahun = waktu_awal.tahun

    if menit >= 60:
        jam = jam + (menit // 60 )
        menit = menit % 60
    else:
        menit = menit    


    while jam >= 24:
        jam = jam - 24
        tanggal , bulan , tahun = nextday(tanggal, bulan , tahun)

    return jadwal(
    tanggal = tanggal,
    bulan = bulan,
    tahun = tahun,
    jam = jam,
    menit = menit,
)

def pilih_kursi(kursi_tersedia: list[int], max_kursi:int ):
    nomor = 0
    valid = False
    while valid == False:
        nomor = int(input("Masukkan Nomor Kursi Yang Anda Pesan :"))
        if nomor >=1 and nomor <= max_kursi:
            if kursi_tersedia[nomor] == 0:
                kursi_tersedia[nomor] = 1
                valid = True
            else:
                print("Maaf, Kursi Sudah Terisi, Silakan Pilih Kursi lain")
                valid = False
        else:
            print("Maaf, Nomor Kursi Tidak Valid , Masukkan Nomor 1 Sampai 50 ")
        return nomor 


def hitung_kasir(harga_dasar:int, jumlah_tiket:int, member:bool):
    subtotal = harga_dasar * jumlah_tiket
    diskon = 0

    if member:
        if jumlah_tiket >= 3:
            diskon = 15
        else:
            diskon = 10 
    else:
        if jumlah_tiket >= 3:
            diskon = 5
        else:
            diskon = 0 

    nominal = (subtotal * diskon) // 100
    total_bayar = subtotal - nominal

    return subtotal , nominal, total_bayar

pesanan = pesawat(
    nama_pesawat= "",
    tamu = penumpang("","",""),
    boardingpass= tiket( 0, 0.0 , 0 , 0, 0),
    takeoff= jadwal(1, 1, 2026, 0, 0),
    tiba=jadwal(1, 1, 2026, 0, 0),
)



#== Program Utama Pembelian Tiket Pesawat ==#
print("SELAMAT DATA DI ... TRAVEL")
print("Pilihan Maskapai")
print("\n1.Garuda \n2.Citilink")
valid = False
while valid == False:
    pesanan.nama_pesawat = str(input("Masukkan Nama Maskapai Yang Anda Cari :"))
    if pesanan.nama_pesawat == "garuda" or pesanan.nama_pesawat =="citilink"  or pesanan.nama_pesawat == "Garuda" or pesanan.nama_pesawat == "Citilink":
        valid = True
    else:
        print("Nama Maskapai Tidak Valid Silakan Coba Sesuai Bacaan Di Layar")
        valid = False

print("Rute Keberangkatan")
print("\n1.Bali - Jakarta \n2.Bali - Lombok \n3.Bali - Pontianak ")
valid = False
while valid == False:
    pesanan.tamu.keberangkatan = str(input("Masukkan Asal Keberangkatan Anda :"))
    if pesanan.tamu.keberangkatan == "Bali" or pesanan.tamu.keberangkatan =="bali":
        valid = True
    else:
        print("Tempat Keberangkatan Tidak Valid Silakan Coba Sesuaikan Dengan Yang Ada di Layar")
        valid = False

valid = False
while valid == False:
    pesanan.tamu.tujuan = str(input("Masukkan Tujuan Anda :"))
    if pesanan.tamu.tujuan == "Jakarta" or pesanan.tamu.tujuan == "Lombok" or pesanan.tamu.tujuan == "Pontianak" or pesanan.tamu.tujuan == "jakarta" or pesanan.tamu.tujuan == "lombok" or pesanan.tamu.tujuan == "pontianak":
        valid = True
        if pesanan.tamu.tujuan == "Jakarta" or pesanan.tamu.tujuan == "jakarta":
            pesanan.boardingpass.gate == "A"
            tam_h = 2
            tam_m = 45
            pesanan.boardingpass.harga = 2300000
        else:
            if pesanan.tamu.tujuan == "Lombok" or pesanan.tamu.tujuan == "lombok":
                pesanan.boardingpass.gate == "B"
                tam_h = 1
                tam_m = 55
                pesanan.boardingpass.harga = 1700000
            else:
                if pesanan.tamu.tujuan == "Pontianak" or pesanan.tamu.tujuan == "pontianak":
                    pesanan.boardingpass.gate == "C"
                    tam_h = 3
                    tam_m = 30
                    pesanan.boardingpass.harga = 3100000
    else:
        print("Tujuan Tidak Valid Silakan Coba Sesuaikan Dengan Yang ada Dilayar")
        valid = False

valid = False
while valid == False:
    pesanan.takeoff.tahun = int(input("Masukkan Tahun Berangkat Anda :"))
    if pesanan.takeoff.tahun >= 2026 and pesanan.takeoff.tahun < 2030:
        valid = True
    else:
        print("Maaf Tahun Tidak Masuk Akal ")

valid_bulan = False
while valid_bulan == False:
    pesanan.takeoff.bulan = int(input("Masukkan Bulan Berangkat Anda :"))
    if pesanan.takeoff.bulan >= 1 and pesanan.takeoff.bulan <=12:
        valid_bulan = True
    else:
        print("Maaf Bulan Tidak Valid")
        valid_bulan = False

max_hari = 30
if pesanan.takeoff.bulan == 2:
    if kabisat(pesanan.takeoff.tahun):
        max_hari = 29
    else:
        max_hari = 28
else:
    if pesanan.takeoff.bulan == 1 or pesanan.takeoff.bulan == 3 or pesanan.takeoff.bulan == 5 or pesanan.takeoff.bulan == 7 or pesanan.takeoff.bulan == 8 or pesanan.takeoff.bulan == 10 or pesanan.takeoff.bulan == 12 :
        max_hari = 31
    else:
        max_hari = 30

valid = False
while valid == False:
    pesanan.takeoff.tanggal = int(input("Masukkan Tanggal Berangkat Anda :"))
    if pesanan.takeoff.tanggal >=1 and pesanan.takeoff.tanggal <= max_hari:
        valid = True
    else:
        print("Maaf Pada Bulan Tersebut Tanggal Tidak Tersedia")
        valid = False

print("Waktu Penerbangan")
print("\n1. 12.30 \n2. 13.15 \n3.15.45")
valid = False
while valid == False:
    pesanan.takeoff.jam = int(input("Masukkan Jam Keberangkatan Anda :"))
    if pesanan.takeoff.jam == 12 or pesanan.takeoff.jam == 13 or pesanan.takeoff.jam == 15:
        valid = True
        if pesanan.takeoff.jam == 12:
            pesanan.takeoff.menit = 30
        else:
            if pesanan.takeoff.jam == 13:
                pesanan.takeoff.menit = 15
            else:
                if pesanan.takeoff.jam == 15:
                    pesanan.takeoff.menit = 45
    
    else:
        print("Maaf Untuk Saat Ini Tidak Ada Jam Keberangkatan Silakan Pilih Jam Yang Tersedia")
        valid = False   


pesanan.tiba = nextmenit(pesanan.takeoff, tam_h , tam_m)
max_tiket = 3
jumlah_tiket = int(input("Masukkan Jumlah Tiket Yang Ingin Anda  Beli (Max Membeli 3) :"))
if jumlah_tiket >= 1 and  jumlah_tiket <= max_tiket and jumlah_tiket <= stok_tiket:
    print("Apakah Anda Memiliki Member")
    print("1. Memiliki")
    print("2. Tidak Memiliki")
    memiliki = int(input("Tolong Pilih 1/2 :"))
    member = False
    if member == 1 :
        member = True
    else:
        member = False

    list_nama = [""] * jumlah_tiket
    list_kursi = [0] * jumlah_tiket

    for i in range(jumlah_tiket):
        print("Nama Penumpang ke-", i + 1)
        list_nama = str(input("Masukkan Nama Penumpang"))
        list_kursi = pilih_kursi(kursi_tersedia, max_kursi)


    subtotal , nominal , total_bayar =hitung_kasir(pesanan.boardingpass.harga,jumlah_tiket, member)

    pesanan.boardingpass.harga = subtotal
    pesanan.boardingpass.diskon = float(nominal)
    pesanan.boardingpass.totalbayar = total_bayar
    stok_tiket = stok_tiket - jumlah_tiket

    print("TIKET PENERBANGAN")
    print("Nama Maskapai        :", pesanan.nama_pesawat)
    print("Keberangkatan Dari   :", pesanan.tamu.keberangkatan)
    print("Tujuan Keberangkatan :", pesanan.tamu.tujuan)
    print("Gate                 :", pesanan.boardingpass.gate)
    print("Waktu Berangkat      :", pesanan.takeoff.tanggal ,"-", pesanan.takeoff.bulan , "-", pesanan.takeoff.tahun , "//", pesanan.takeoff.jam , ":", pesanan.takeoff.menit)
    print("Waktu Tiba           :", pesanan.tiba.tanggal ,"-", pesanan.tiba.bulan , "-", pesanan.tiba.tahun , "//", pesanan.tiba.jam , ":", pesanan.tiba.menit)    

    for i in range(jumlah_tiket):
        print("Nama Penumpang :", list_nama)
        print("Nomor Kursi :",list_kursi)

    print("Jumlah Tiket Yang Dibeli:Rp.", jumlah_tiket)
    print("Total Biaya Tiket       :Rp.", pesanan.boardingpass.harga)
    print("Potongan Harga          :Rp.", pesanan.boardingpass.diskon)
    print("Total Pembayaran        :Rp.", pesanan.boardingpass.totalbayar)
else:
    print("Mohon Maaf Tiket Anda Tidak Valid")


