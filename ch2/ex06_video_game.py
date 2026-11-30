"""Υπολογίζει τις ώρες που περνάει ο χρήστης στο παιχνίδι βίντεο το έτος."""

days_in_year = 365
minutes_in_hour = 60

# Data input
minutes = int(input("Πόσα λεπτά περνάς στα βιντεοπαιχνίδια ανά ημέρα; "))

# Data processing
total_hours = minutes * days_in_year // minutes_in_hour
total_minutes = total_hours * minutes_in_hour

# Data output
print(f"Περνάς συνολικά {total_hours} ώρες στα βιντεοπαιχνίδια το έτος, που ισοδυναμεί με {total_minutes} λεπτά το έτος.")