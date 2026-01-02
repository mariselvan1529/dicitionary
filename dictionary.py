#task 1
Student={"Name":"Mari","Age":23,"Mark":389}
print(Student)

#task 2
print(Student["Name"])

#task 3
Student["Grade"]="A"
print(Student)

#task 4
Student.update({"Mark":400})
print(Student)

#task 5
Student.pop("Age")
print(Student)

#task 6
if "email" in Student:
    print("email exist")
else:
    print("email doesn't exist")

#task 7
print(Student.keys())

#task 8
print(Student.values())

#task 9
for key,value in Student.items():
    print(key,"-",value)

#task 10
Marks={"Tamil":80,"English":90,"Maths":60,"Science":70,"Social_Science":80}
Student=sum(Marks.value())
print("Marks of student:",Student)

#task 11
Student=sum(Marks.value())
print("Max of student mark:",Student)

#task 12
Student=len(Marks.value())
print("length of student mark:",Student)
Student=len(Marks.value())
print("length of student mark:",Student)

#task 13
a=["city","Depaertment"]
b=["Madurai","Data anlyst"]
c=dict(zip(a,b))

#task 14
Student2=Student.copy()
print("student2",student2)

#task 15



