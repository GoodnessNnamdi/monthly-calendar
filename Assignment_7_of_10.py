
import calendar

year = input("Dont overthink it, just type in the first year on your mind: ")

while True:
    if len(year) !=4 or not year.isdigit():
        print("Oops🤭, let's try that again,")
        year = input("Use the calender year format: ")
    else:
        print("Good girl😘.")
        break
        

months_list = { "January" : 1, "February" : 2, "March" : 3, 
              "April" : 4, "May" : 5, "June" : 6, 
              "July" : 7, "August" : 8, "September" : 9, 
              "October" : 10, "November" : 11, "December" : 12 }

while True:
    month_str= input("Enter your choiced month (1-12 or month name): ").title()
    
    if month_str.isdigit():
       month_num = int(month_str)
       if 1 <= month_num <= 12:
        break
    
    elif month_str.title() in months_list:
        month_num = months_list[month_str.title()]
        break
    
    print("Error. Enter a number from 1 - 12 or a valid month name.")

print(f"Year: {year}")
print(f"Month: {month_num}/{calendar.month_name[month_num]}")

print("\nCalendar:\n")
print(calendar.month(int(year), month_num))
