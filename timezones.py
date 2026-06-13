#time zones + current data
from datetime import datetime, timezone

NA = {"HST": -2,"PST": 0,"MST": 1,"CST": 2,"EST": 3,"UTC": 8}
Months = {1:31,2:28,3:31,4:30,5:31,6:30,7:31,8:31,9:30,10:31,11:30,12:31}
def printList(NA):
    print("Choose one of these timezones: ")
    for key,value in NA.items():
        print(f"{key}")
def typeCheck(NA):
    time = input("Which time zone? ").upper().replace(" ","")
    while time not in NA:
        time = input("Which time zone? ").upper().replace(" ", "")
    return time
printList(NA)

choice = typeCheck(NA)
currentTime = datetime.now(timezone.utc)

year = currentTime.year
month = currentTime.month
day = currentTime.day

if year % 4 == 0 and year % 100 != 0 or year % 400 == 0: # Leap year check
    Months[2] += 1 # 28 days -> 29 days on leap years
if Months[month] == day:
    if month != 12 and month % 12 + 1 >= 10:
        month = str(month % 12 + 1)
    else:
        if month % 12 + 1 == 1:
            year += 1 # 12 -> 1 means new year
        month = "0" + str(month % 12 + 1) # month % 12 + 1 is one digit
    day = "01"
    today = str(year) + "-" + str(month) + "-" + day
else:
    today = currentTime.date()

Hour = currentTime.hour + NA[choice] - 8 # UTC
if Hour < 0:
    if type(day) == str:
        day = int(day)
    if type(month) == str:
        month = int(month)
    if day - 1 == 0:
        month = month % 12 - 1
        if month == -1: # December -> November
            month = 11
        if month == 0:
            month = 12 #Jan -> December
        day = Months[month]
    else:
        day -= 1 # Exceeded
    if len(str(month)) == 1:
        month = "0" + str(month)
    if len(str(day)) == 1:
        day = "0" + str(day)
    today = str(year) + "-" + str(month) + "-" + str(day)

Hour = Hour % 24
Minute = currentTime.minute
Seconds = currentTime.second

if len(str(Seconds)) == 1:
    temp = str(Seconds)
    Seconds = "0" + temp #.second will only have 1 digit if the current seconds is between 0 and 9.
if len(str(Minute)) == 1:
    temp = str(Minute)
    Minute = "0" + temp#.minute will only have 1 digit if the current seconds is between 0 and 9.
if Hour >= 12:
    if Hour == 0:
        Hour = "12" + ":" + str(Minute) + ":" + str(Seconds) + " PM"
    else:
        Hour = str(Hour % 12) + ":" + str(Minute) + ":" + str(Seconds) + " PM"
else:
    Hour = str(Hour % 12) + ":" + str(Minute) + ":" + str(Seconds) + " AM"
print(today)
print(Hour)