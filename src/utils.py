import pandas as pd
from datetime import datetime
import os

def save_to_report(data, alerts):
    if not os.path.exists('reports'):
        os.makedirs('reports')
    
    report_entry = {
        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "City": data['name'],
        "Temp": data['main']['temp'],
        "Humidity": data['main']['humidity'],
        "Alerts_Triggered": " | ".join(alerts) if alerts else "None"
    }
    
    df = pd.DataFrame([report_entry])
    filename = f"reports/weather_history.csv"
    
    # Append to CSV if it exists, otherwise create new
    df.to_csv(filename, mode='a', header=not os.path.exists(filename), index=False)
    return filename