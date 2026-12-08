aantalGekochtStuks= int(input())
prijsPerStuk= float(input())
aantalBarcodesVrCoupon= int(input())
MilesPerCoupon= int(input())

spent= aantalGekochtStuks*prijsPerStuk
aantalCoupons= aantalGekochtStuks/aantalBarcodesVrCoupon
miles= aantalCoupons * MilesPerCoupon

print(f"Phillips spendeerde ${spent}" f" voor {miles} frequent flyer mijlen.")
# stel 10 gekocht van elk 1 euro
# 5 codes nodig voor coupon
# 100 miles per coupon

# hoeveel € gespendeerd?
# hoeveel miles heeft hij?
# 10 *1 = 10 euro gespendeerd
# aantalstuks/codespercoupon = totaalAantalcoupons
# totaalMiles= totaalAantalCoupons*milesPerCoupon
