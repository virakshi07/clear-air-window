import json
from urllib.request import urlopen

URL = ("https://air-quality-api.open-meteo.com/v1/air-quality"
       "?latitude=17.66&longitude=75.91"
       "&hourly=pm2_5&timezone=Asia%2FKolkata&forecast_days=2")

def best_hours(top=3):
    with urlopen(URL, timeout=10) as r:
        data = json.load(r)["hourly"]
    hours = [
        (pm, t) for t, pm in zip(data["time"], data["pm2_5"])
        if pm is not None and 6 <= int(t[11:13]) <= 18
    ]
    return sorted(hours)[:top]

for pm, t in best_hours():
    print(t.replace("T", " "), "PM2.5:", pm)
