print("__________PEGASUS BATTERY CALCULATOR__________")

voltage = float(input("Enter battery voltage (V): "))
current = float(input("Enter current (A): "))
power = voltage * current

print("\n___________RESULTS__________")
print("Voltage: ", voltage, "V")
print("Current: ", current, "A")
print("Power: ", power, "W")
