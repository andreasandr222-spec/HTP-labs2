"""Μετατρέπει ώρες σε λεπτά και δευτερόλεπτα"""

# Data Input
hours = int(input("Δώσε τις ώρες: "))

# Data Processing
minutes = hours * 60
seconds = hours * 3600

# Data Output
print(f"{hours} ώρες είναι {minutes} λεπτά και {seconds} δευτερόλεπτα.")