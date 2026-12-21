from datetime import datetime
from datetime import date
""" 
current_time=datetime.now()
print(current_time)

current_date=date.today()
print(current_date) 

dob='2008-03-31'
dob_dt=datetime.strptime(dob,'%Y-%m-%d')
print(type(dob_dt))

user_age=(current_time-dob_dt).days//365
print(user_age)

user_date_week = dob_dt.strftime("%A")
print(user_date_week)
 """
""" date_1='2025-01-05'
date_2='2020-05-02'
#find the number of days between above days
dt_1=datetime.strptime(date_1,'%Y-%m-%d')
dt_2=datetime.strptime(date_1,'%Y-%m-%d')
diff=dt_1-dt_2
print(type(diff))
print(diff.days)
from datetime import timedelta
seven_days_ago=current_date-timedelta(weeks=2)
print(seven_days_ago) """
""" 
#ask user for his DOB
#Display the message as days until your next birthday (calculated_days)
#if birthday today then display Haappy Birthday
 """

