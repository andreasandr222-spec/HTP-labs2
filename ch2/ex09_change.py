"""Υπολογίζει τα ρέστα σε € και λεπτά για ένα ποσό που εισάγει ο χρήστης."""

cents_in_euro = 100

# Data input
price = float(input("Εισάγεται την τημή σε €: "))
paid = float(input("Εισάγεται το ποσό που πληρώσατε σε €: "))

# Data processing
paid_in_cents = (paid * cents_in_euro)
price_in_cents = price * cents_in_euro
change = paid_in_cents - price_in_cents
euros = change // cents_in_euro
cents = change % cents_in_euro

# Data output
print(f"Τα ρέστα είναι: {euros} € και {cents} λεπτά.")