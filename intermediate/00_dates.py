from datetime import datetime

now = datetime.now() # → toda fecha y hora
date = now.strftime("%d/%m/%Y") # → fecha
time = now.strftime("%H:%M:%S") # → hora formateada
day = now.day
month = now.month
year = now.year
weekdayNumber = now.weekday()
timestamp = now.timestamp()
print(f"Fecha actual: {date}")
print(f"Hora actual: {time}")
print(f"Día actual: {day}")
print(f"Mes actual: {month}")
print(f"Año actual: {year}")
print(f"Nro. del día de la semana actual: {weekdayNumber}")
print(f"El timeStamp es: {timestamp}")