marks = {
    "priya": 90,
    "rahul": 85,
    "anu": 95
}
print(marks)
name = input("enter name to search: ")
if name in marks:
    print(name, "marks:", marks[name])
else:
    print("not found")