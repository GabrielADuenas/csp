print("Temperature Warning System")

temp = float(input("Enter temperature:"))

if temp < 50 :
    print("Too cold")
elif temp > 50:
    print("Too Hot")
elif temp == "50":
    print("Perfect Temperature")
else:
    print("Error")