# 1. twee getallen en product
g1 = int(input("geef 1ste getal in: "))
g2 = int(input("geef 2de getal in: "))
product = g1*g2
print(f'het product van de getallen {g1} en {g2} is {product}')
# 2. twee getallen en dubbel daarvan
dubbel= (g1+g2)*2
print(f'het dubbel van de getallen is {dubbel}')

# 3. delingen
# 17/5 geeft 3.4
# 17 // 5 geeft 3
# 17 % 5 geeft 2

# 4.
aantal= int(input("geef het aantal eieren: "))
volleDozen= aantal // 6
overigeEi= aantal % 6
print(f'met {aantal} eieren kan je {volleDozen} dozen '
     f'vullen en heb je {overigeEi} eieren over')

# 5.
minuten= int(input("geef aantal minuten: "))
uren= minuten // 60
overigeMin= minuten % 60
print(f"{minuten} is {uren} uren en {overigeMin} minuten")

# f-strings en formatting
# 6.
prijs= float(input("geef een prijs: "))
print(f"de prijs is €{prijs:.2f}")
# 7. 
print('f\nf')

# strings
hi= "hallo grote wereld"
# 9.
hiTitled= '_'.join(hi.title().split())
print(hiTitled)
# 10.
lowerCase= hiTitled.replace('_', ' ').lower()
print(lowerCase)

# tuples en lijsten
# 13.
steden= ("brugge", "gent", "oostende")
print(steden[1])
