def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9

def celsius_to_kelvin(c):
    return c + 273.15

def kelvin_to_celsius(k):
    return k - 273.15

print("===== Temperature Converter =====")
print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")
print("3. Celsius to Kelvin")
print("4. Kelvin to Celsius")

choice = int(input("Enter your choice (1-4): "))

if choice == 1:
    c = float(input("Enter temperature in Celsius: "))
    print("Temperature in Fahrenheit:", celsius_to_fahrenheit(c), "°F")

elif choice == 2:
    f = float(input("Enter temperature in Fahrenheit: "))
    print("Temperature in Celsius:", fahrenheit_to_celsius(f), "°C")

elif choice == 3:
    c = float(input("Enter temperature in Celsius: "))
    print("Temperature in Kelvin:", celsius_to_kelvin(c), "K")

elif choice == 4:
    k = float(input("Enter temperature in Kelvin: "))
    print("Temperature in Celsius:", kelvin_to_celsius(k), "°C")

else:
    print("Invalid Choice!")