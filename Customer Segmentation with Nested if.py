'''A CRM system classifies customers based on age and monthly income (float). The rules are:
Young (age < 25):
Income < 5000 → "Young Low Income"
Income ≥ 5000 → "Young High Income"
Adult (25 ≤ age < 60):
Income < 5000 → "Adult Low Income"
Income ≥ 5000 → "Adult High Income"
Senior (age ≥ 60):
Only "Senior" (income doesn't matter)
Task:
Read age (int) and income (float) from the user.
Use if-elif-else and nesting to set the variable segment.
Display the segment.'''


age = int(input('Age: '))
income = float(input('Income: '))

if (age < 25): 
    if (income < 5000):
        print("Young Low Income")
    else:
        print('Young High Income')
elif (age >= 25 and age < 60):
    if (income < 5000):
        print("Adult Low Income")
    else:
        print('Adult High Income')
else:
    print('Senior')