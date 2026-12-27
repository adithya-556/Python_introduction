# Temperature converter
celsius = float(input("Enter the temperature:"))
# calculations

Fahrenheit = (celsius*(9/5))+32
Kelvin = celsius + 273.15
print("=" * 50)
print("TEMPERATURE CONVERTER".center(40))
print("=" * 50)
print(f"Celsius    : {celsius:.2f} °C")
print(f"Fahrenheit : {Fahrenheit:.2f} °F")
print(f"Kelvin     : {Kelvin:.2f} K")
print("=" * 50)
