"""Υπολογίζει τον μέσο όρο των τριών βαθμών που εισάγει ο χρήστης και εμφανίζει το αποτέλεσμα στην οθόνη."""

# Data input
grade1 = int(input("Εισάγετε τον πρώτο βαθμό: "))
grade2 = int(input("Εισάγετε τον δεύτερο βαθμό: "))
grade3 = int(input("Εισάγετε τον τρίτο βαθμό: "))

# Data processing
average = (grade1 + grade2 + grade3) // 3

# Data output
print(f"Ο μέσος όρος των βαθμών είναι: {average}")