"""Μετατρέπει τις ημέρες σε έτη και μήνες."""

days_in_years = 365
days_in_months = 30

# Data input
days = int(input("Πόσες ημέρες; "))

# Data processing
years = days // days_in_years
months = (days % days_in_years) // days_in_months
days = (days % days_in_years) % days_in_months

# Data output
print(f"{years} έτη, {months} μήνες και {days} ημέρες.")