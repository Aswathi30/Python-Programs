from datetime import datetime 
from datetime import date
today_date=date.today()
time_now = datetime.now().strftime('%H:%M:%S')
print(f'The date today is {today_date}')
print(f'The time now is {time_now}')