
prijs= 24.95
korting= 40
aantal= 60

# prijs per boek met korting
prijsMetKorting= prijs * (1-korting/100)
print(f"prijs met korting is: €{prijsMetKorting:.2f}")

# totale prijs voor 60 boeken   
totaalprijsBoeken= prijsMetKorting * aantal

# verzendkosten
verzendkosten= 3 + (aantal-1) * 0.75

totaal= totaalprijsBoeken + verzendkosten

print(f"de winkel betaalt in totaal: €{totaal:.2f}")