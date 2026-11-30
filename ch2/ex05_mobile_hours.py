"""Υπολογίζει τις ώρες που περνάει ο χρήστης στο κινητό το έτος."""

days_in_year = 365
hours_in_day = 24

# Data input
hours = int(input("Πόσες ώρες περνάς στο κινητό ανά ημέρα; "))

# Data processing
total_hours = hours * days_in_year
total_days = total_hours // hours_in_day

# Data output
print(f"Περνάς συνολικά {total_hours} ώρες στο κινητό το έτος, που ισοδυναμεί με {total_days} ημέρες το έτος.")