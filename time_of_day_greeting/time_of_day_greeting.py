'''
    Very short python code that greets the user
    based on the time of day.
    
    - Uses the 'datetime' class inside the 'datetime' module to
        get an instance of the date and time
    - Uses the 'now' method to get a datetime object 
    - Uses 'strftime %H' to get the hour in 24hr format.
'''

from datetime import datetime

hour = datetime.now().strftime("%H")

# Range ends at one number more than is needed because
# range(x, y)' starts from x and ends at the number
# jsut before y

# Eg: list( range(0, 4) ) returns [0, 1, 2, 3] 

if int(hour) in range(0, 12):
    time_of_day = "Morning"
    
elif int(hour) in range(12, 18):
    time_of_day = "Afternoon"
    
else:
    time_of_day = "Evening"

print(f"Good {time_of_day}")