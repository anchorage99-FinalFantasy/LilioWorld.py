# --- Header / Plan Title ---
print()
print ("Prefer January 2027 Plan")


# Hourly Rate: $26.00
# Normal Hours: 40

# --- ANSI Color Definitions ---
green = "\033[32m"
rest = "\033[0m"

amber = "\033[38;5;214m"
rest = "\033[0m"

yellow = "\033[33m"
rest = "\033[0m"

# --- Color Legend Output ---
print ("Color Guide. \n")

print ("\U0001F7E2 Green = Positive/Protected.")
print ("\U0001F7E0 Amber = Important Money Reserved/ Obligation.")
print ("\U0001F7E1 Yellow = Caution. \n")
print()

# --- Section 1: User Input and Income Calculation ---
print ("1. Income Withdrawal: \n")

hourly_pay = float(input("Enter your hourly pay rate: "))
regular_hours = float(input("Enter your regular hours worked: "))
estimated_annual_earnings = hourly_pay * regular_hours * 52
estimated_gross_income = 87000
estimated_gross_income = estimated_annual_earnings + estimated_gross_income
label = "Propose Gross 401(k) withdrawal. "
print()

# --- Summary Table Data Setup ---
rows = [
    ("Hourly Pay Rate.", '$' + format(hourly_pay, ',.2f')),
    ("Regular Hours Worked.", 'hrs ' + format(regular_hours, ',.2f')),
    ("Estimated Annual Earnings.", '$' + format(estimated_annual_earnings, ',.2f')),
    ("Proposed Gross 401(k) withdrawal.", '$' + format(87000, ',.2f')),
    ("Estimated 2027 Gross Income.", '$' + format(estimated_gross_income, ',.2f'))
]

# --- Table Header and Loop Output ---
print(f"{'Item.':<40}{'Amount ($)':>20} ")
print("-"*61)
for label_text, value_text in rows:
    print(f"{label_text:<40}{value_text:>20}")