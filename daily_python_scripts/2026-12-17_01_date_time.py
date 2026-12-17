# Daily script: date_time
# Generated: 2026-12-17T15:30:24.250047

from datetime import datetime,timedelta
now=datetime.now()
print(f"Now: {now}, Tomorrow: {(now+timedelta(days=1)).date()}")
