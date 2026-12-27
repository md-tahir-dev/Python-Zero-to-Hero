# Write a Python program to convert the current date into milliseconds.
# Current date: 2026-10-17 03:57:00.123456
# Milliseconds since epoch: 1781879820123
from datetime import datetime
date=datetime.now()
milliseconds=int(date.timestamp()*1000)
print(f"Current date: {date}")
print(f"Milliseconds since epoch: {milliseconds}")