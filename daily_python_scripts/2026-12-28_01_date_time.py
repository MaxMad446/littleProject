# Daily script: date_time
# Generated: 2026-12-28T19:37:05.801999

from datetime import datetime,timedelta
now=datetime.now()
print(f"Now: {now}, Tomorrow: {(now+timedelta(days=1)).date()}")
