import random

def sensor():
    return random.randint(1, 99)

print("\nSensor Alert System:")
for val in iter(sensor, 99):
    print("Sensor:", val)
print("🚨 Alert: Critical value 99 reached!")
