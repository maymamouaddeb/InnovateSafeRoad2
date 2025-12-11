# Simulated V2V/V2I alerts using in-memory events
# Run: python iot/mqtt_sim.py
# Outputs: iot/alerts.log

import time, random

VEHICLES = ['A','B','C','D']

def simulate_distance():
    # meters
    return max(0, random.gauss(30, 10))

def collision_risk(d):
    return d < 10

with open('iot/alerts.log','w') as log:
    for step in range(50):
        v1, v2 = random.sample(VEHICLES, 2)
        d = simulate_distance()
        if collision_risk(d):
            msg = f'ALERT: {v1}-{v2} distance {d:.1f}m -> COLLISION RISK\n'
            print(msg.strip())
            log.write(msg)
        time.sleep(0.05)
