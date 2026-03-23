print("selamat datang di calculator")
nama = input("nama kamu siapa")
berat = float (input("berapa berapa berat badan kamu"))
tinggi =float (input("berapa tinggi kamu"))
bmi = berat / ((tinggi / 100) ** 2)
bmi_bulat = round(bmi,2)
print(f"\n halo{nama},bmi kamu adalah {bmi_bulat}")
if bmi < 18.5:
    print("kamu kekurangan berat badan")
elif bmi < 25:
    print("berat kamu normal")
else:
    print("kamu kelebihan berat badan")
