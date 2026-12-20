# Daily script: date_time
# Generated: 2026-12-20T14:59:03.187726

from datetime import datetime,timedelta
now=datetime.now()
print(f"Now: {now}, Tomorrow: {(now+timedelta(days=1)).date()}")
