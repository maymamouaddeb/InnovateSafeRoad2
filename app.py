# Minimal dashboard placeholder
# Run: python dashboard/app.py
import csv
import os
from time import sleep

print('--- InnovateSafe Road Dashboard (placeholder) ---')

det_path = os.path.join('cv','detections.csv')
if os.path.exists(det_path):
    with open(det_path) as f:
        r = list(csv.DictReader(f))
        print(f'Detections rows: {len(r)}')
else:
    print('No detections.csv yet')

alerts_path = os.path.join('iot','alerts.log')
if os.path.exists(alerts_path):
    with open(alerts_path) as f:
        lines = f.readlines()
        print(f'Recent alerts: {len(lines)}')
        for line in lines[-5:]:
            print(line.strip())
else:
    print('No alerts.log yet')

print('Dashboard loop (press Ctrl+C to exit)')
for i in range(5):
    sleep(1)
    print(f'Heartbeat {i+1}')
