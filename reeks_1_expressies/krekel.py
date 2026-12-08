
tjirpsPerMin= int(input())

# temp in Fahrenheit
tempF= 50 + (tjirpsPerMin - 40)/4
# temp in Celsius
tempC= 10 + (tjirpsPerMin - 40)/7

print(f"temperatuur (Fahrenheit): {tempF}"
      f"\ntemperatuur (Celsius): {tempC}")
