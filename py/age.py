from datetime import datetime

# 1. Get user's date of birth
dob_input = input("📅 Enter your Date of Birth (YYYY-MM-DD): ")

try:
    # 2. Convert to datetime object
    dob = datetime.strptime(dob_input, "%Y-%m-%d")

    # 3. Get current date
    today = datetime.today()

    # 4. Calculate years, months, days properly
    years = today.year - dob.year
    months = today.month - dob.month
    days = today.day - dob.day

    # Adjust if birth month/day hasn't occurred yet this year
    if days < 0:
        months -= 1
        # Borrow days from previous month
        from calendar import monthrange
        prev_month_days = monthrange(today.year, today.month - 1 or 12)[1]
        days += prev_month_days

    if months < 0:
        years -= 1
        months += 12

    # 5. Output
    print("\n🎉 Your Age is:")
    print(f"{years} years, {months} months, {days} days old.")

except ValueError:
    print("⚠️ Please enter date in YYYY-MM-DD format only!")
