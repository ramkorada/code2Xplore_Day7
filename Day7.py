data = input("Enter energy readings separated by space: ")

values = data.split()

nums = []
for i in values:
    nums = nums + [int(i)]

values = nums

result_data = {
    "efficient": [],
    "moderate": [],
    "high": [],
    "invalid": []
}

for i in values:
    if i < 0:
        result_data["invalid"] = result_data["invalid"] + [i]
    elif i <= 50:
        result_data["efficient"] = result_data["efficient"] + [i]
    elif i <= 150:
        result_data["moderate"] = result_data["moderate"] + [i]
    else:
        result_data["high"] = result_data["high"] + [i]

valid = []
for i in values:
    if i >= 0:
        valid = valid + [i]

total = 0
for i in valid:
    total = total + i

n = len(values)

info = (total, n)

high_c = len(result_data["high"])
eff_c = len(result_data["efficient"])
mod_c = len(result_data["moderate"])

diff = eff_c - mod_c
if diff < 0:
    diff = diff * -1

if high_c > 3:
    ans = "Energy Waste Detected"
elif diff <= 2:
    ans = "Efficient Campus"
elif total > 600:
    ans = "Energy Waste Detected"
else:
    ans = "Moderate Usage"

print("\n--- Energy Report ---")
print("Efficient:", result_data["efficient"])
print("Moderate:", result_data["moderate"])
print("High:", result_data["high"])
print("Invalid:", result_data["invalid"])
print("Total Consumption:", info[0])
print("Number of Buildings:", info[1])
print("Result:", ans)
