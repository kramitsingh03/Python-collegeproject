import csv

a = [3]  # Assuming 'a' is initialized with some data

# Open the file
with open("area.csv", "r") as csv_file:
    csv_read = csv.reader(csv_file)
    for line in csv_read:
        a.append(line)

a = list(a[2])
length = int(a[0])
breadth = int(a[1])
area = length * breadth
a.append(area)
print("a :",a)
# For writing into a file
with open("area.csv", "w", newline='') as csv_file:  # Added 'newline' parameter
    csv_write = csv.writer(csv_file)
    csv_write.writerow(["length", "breadth", "area"])
    csv_write.writerow([length, breadth, area])

print(f"Area of rectangle = {area}")

