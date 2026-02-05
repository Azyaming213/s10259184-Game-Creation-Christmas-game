def print_calendar(days, first_day):
    days_of_week = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
    print(" ".join(days_of_week))
    offset = days_of_week.index(first_day)
   
    for _ in range(offset):
        print("   ", end=" ")

    for day in range(1, days + 1):
        print(f"{day:3}", end=" ")
        if (day + offset) % 7 == 0:
            print()

    print()
days = int(input("Enter number of days: "))
first_day = input("When is the first day of the week: ").capitalize()

print_calendar(days, first_day)