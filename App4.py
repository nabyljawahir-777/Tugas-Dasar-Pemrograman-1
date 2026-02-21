price = int(input("Masukan Harga: "))
bayar = int(input("Bayar: "))
if (price > bayar):
    print ("uang tidak mencukkupi")
elif (price < 100000):
    print ("sisa uang: ",bayar - price)
elif (price >= 100000):
    print ("sisa uang: ",bayar - (price - (price * 0.10)))