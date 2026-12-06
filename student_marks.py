#Program to find the total marks, average marks and grade of a student
math=int(input("Enter the mathematics mark:"))
python=int(input("Enter the python mark:"))
chem=int(input("Enter the chemistry mark:"))
total=math+python+chem
print("Total marks are:",total)
avg=(math+python+chem)/3
print("Average marks are:",avg)
if avg>=80:
    print("The student has recieved an A grade")
elif avg>=60:
    print("The student has revieved a B grade")
else:
    print("The student has revieved a C grade")
