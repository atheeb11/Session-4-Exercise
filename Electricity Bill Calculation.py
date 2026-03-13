usage = float(input("Enter electricity usage (kWh): "))

if usage <= 100:
    cost = usage * 0.10
elif usage <= 300:
    cost = usage * 0.15
else:
    cost = usage * 0.20

print("Total electricity bill: $", cost)