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
try:
	bidang=int(input("masukan pilihan anda (1|2|3|4|5|6|7|8) : "))

	match bidang:
		case 1:
			sisi=int(input("masukan sisi : "))
			luas_persegi = sisi * sisi
			print(f"luas persegi : {luas_persegi}")
		case 2:
			panjang=int(input("masukan panjang : "))
			lebar=int(input("masukan lebar : "))
			luas_persegi_panjang = panjang * lebar
			print(f"luas persegi panjang : {luas_persegi_panjang}")
		case 3:
			alas=int(input("masukan alas : "))
			tinggi=int(input("masukan tinggi : "))
			luas_segitiga =1/2 * alas * tinggi
			print(f"luas segitiga : {luas_segitiga}")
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
		
		
		