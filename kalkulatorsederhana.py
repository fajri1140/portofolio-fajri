def keliling_persegi(sisi):
    return 4 * sisi
def luas_persegi(sisi):
    return sisi * sisi
def keliling_persegi_panjang(panjang, lebar):
	return 2 * (panjang + lebar)
def luas_persegi_panjang(panjang, lebar):
	return panjang * lebar
def keliling_segitiga (a, b, c):
	return a + b + c
def luas_segitiga (alas, tinggi):
	return 0,5 * alas * tinggi
def keliling_lingkaran(r):
	return 2 * 3.14 * r
def luas_lingkarann(r):
	return 3.14 * r * r
def main ():
    print("   program luas bidang 2 dimensi   ")
    print("===================================")
    print("  menghitung luas bidang 2 dimensi ")
    print("===================================")
    print("1. persegi")
    print("2. persegi panjang")
    print("3. segitiga")
    print("4. lingkaran")
    print("5. jajar genjang")
    print("6. belah ketupat")
    print("7. trapesium")
    print("8. oval/elips")

    while True:
        try:
            bidang=int(input("masukan pilihan anda (1|2|3|4|5|6|7|8) : "))

            match bidang:
                case 1:
                    sisi=float(input("masukan sisi : "))
                    print("persegi")
                    print("pilihlah perhitungan")
                    print("1. keliling")
                    print("2. luas")
                    pilihan_perhitungan=int(input("masukan input"))
                    
                    match pilihan_perhitungan :
                        case 1:
                            print(f"keliling persegi : {keliling_persegi(sisi)}")
                        case 2:
                            print(f"luas persegi : {luas_persegi(sisi)}")
                        case _:
                              print("pilihan tidak valid !")

                case 2:
                    print("persegi panjang")
                    panjang = float(input("masukan panjang : "))
                    lebar = float(input("masukan lebar : "))
                    print("pilihlah perhitungan ")
                    print("1, keliling")
                    print("2. luas")
                    pilihan_perhitungan=int(input("masukan perhitungan : "))

                    match pilihan_perhitungan:
                        case 1:
                            print(f"keliling_persegi_panjang : {keliling_persegi_panjang(panjang, lebar)}")
                        case 2:
                            print(f"luas_persegi_panjang : {luas_persegi_panjang(panjang, lebar)}")

                case 3:
                    print("segitiga")
                    a = float(input("masukan "))
                case 4:
                    jari=int(input("masukan jari jari : "))
                    luas_lingkaran = 3.14 * jari * jari
                    print(f"luas lingkaran : {luas_lingkaran} ")
                case 5:
                    alas=int(input("masukan alas : "))
                    tinggi=int(input("masukan tinggi : " ))
                    luas_jajar_genjang = alas * tinggi
                    print(f"luas jajar genjang : {luas_jajar_genjang}")
                case 6:
                    diagonal1=int(input("masukan diagonal 1 : "))
                    diagonal2=int(input("masukan diagonal 2 : "))
                    luas_belah_ketupat = 0.5 * diagonal1 * diagonal2
                    print(f"luas belah ketupat : {luas_belah_ketupat}")
                case 7:
                    sisi_sejajar=int(input("masukan jumlah sisi yang sejajar : "))
                    tinggi=int(input("masukan tinggi : " ))
                    luas_trapesium = 0.5 * sisi_sejajar * tinggi
                    print(f"luas trapesium : {luas_trapesium}")
                case 8:
                    jari_jari1=int(input("masukan jari jari : "))
                    jari_jari2=int(input("masukan jari jari : "))
                    luas_oval =0.5 * jari_jari1 *jari_jari2
                    print(f"luas oval : {luas_oval} ")
                case _:
                    print("pilihan salah , program berenti")
                    exit()
        except:
            print("pilihan salah , program berenti")
            exit()
            
            
		