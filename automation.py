import requests
import datetime

response = requests.get("https://api.exchangerate.host/latest")
data = response.json()

with open("report.txt", "a") as f:
    f.write(f"{datetime.date.today()} - EUR: {data['rates']['EUR']}\n")
