# Interactive  Temperature Converter

print("🌡️ Temperature Converter 🌡️")
print("----------------------------")

try:
    while True:
        print("\nChoose Conversion Type:")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3, Celsius to Kelvin")
        print("4, Kelvin to calsius")
        print("5, Exit")

        # get user choice
        choice = int(input("\nEnter your choice (1-5)"))

        #  Celsius  → Fahrenheit
        if choice == 1:
            celsius = float(input("Enter temperature in Celsius: "))
            fahrenheit = (celsius * 9 /5) + 32
            print(f"{celsius}°C = {fahrenheit:.2f}°C")

        # Fahrenheit → Celsius
        elif choice == 2:
            fahrenheit = float(input("Enter temperature in Fahrenheit: "))
            celsius = (fahrenheit - 32) * 5/9
            print(f"{fahrenheit}°F = {celsius:.2f}°C")

        # Celsius → Kelvin
        elif choice == 3:
            celsius = float(input("Enter temperature in Celsius: "))
            kelvin = celsius + 273.15
            print(f"{celsius}°C = {kelvin:.2f}K")


        elif choice == 4:
            kelvin = float(input("Enter temperature in Kelvin: "))
            celsius = kelvin - 273.15
            print(f"{kelvin}K = {celsius:.2f}°c")

        elif choice == 5:
            print("\nThank You!")
            break

        else:
            print("❌ Invalid choice! Please select between 1–5.")

except KeyboardInterrupt:
            print("❌ Invalid choice.")

