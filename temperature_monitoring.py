# Temperature Monitoring System
# Generates random temperature every 2 seconds
# Compares with user-defined limits

import random
import time

# Taking minimum and maximum temperature limits
min_limit = float(input("Enter Minimum Temperature Limit: "))
max_limit = float(input("Enter Maximum Temperature Limit: "))

print("\nTemperature Monitoring System Started...\n")

# Run monitoring 10 times
for i in range(10):

    # Generate random temperature between -10 and 60
    temperature = round(random.uniform(-10, 60), 2)

    print("Current Temperature:", temperature, "°C")

    # Compare with limits
    if temperature < min_limit:
        print("⚠ ALERT: Temperature is BELOW minimum limit!\n")

    elif temperature > max_limit:
        print("⚠ ALERT: Temperature is ABOVE maximum limit!\n")

    else:
        print("✅ Temperature is within safe range.\n")

    time.sleep(2)  # Wait 2 seconds

print("Monitoring Stopped.")