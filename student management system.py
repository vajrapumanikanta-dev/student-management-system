students = [
    {
        "id": 101,
        "name": "Rahul",
        "marks": 90
    },
    {
        "id": 102,
        "name": "Priya",
        "marks": 95
    }
]

while True:

    print("\n===== STUDENT MANAGEMENT =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Find Highest Marks")
    print("5. Find Average")
    print("6. Sort by Marks")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice==1:
        student_id=int(input("enter id of student"))
        name = input("Enter student name: ")
        marks = int(input("Enter marks: "))

        student={
            "id":student_id,
            "name":name,
            "marks":marks
        }

        students.append(student)
        print("studenet sucessfully added\n")
    
    elif choice==2:

        if len(students)==0:
            print("first add student details...")

        else:
            print("\n----- STUDENT DETAILS -----")

            for student in students:
                print("name :",student["name"])
                print("student id :",student["id"])
                print("marks of student :",student["marks"])

    elif choice==3:

        if len(students)==0:
            print("first add student details...")

        else:

            search_id = int(input("Enter student ID: "))

            for student in students:
                if search_id == student["id"]:
                    print("name :", student["name"])
                    print("student id :", student["id"])
                    print("marks :", student["marks"])

    elif choice==4:

        if len(students)==0:
            print("first add student details...")

        else:
            highest=students[0]

            for student in students:

                if student["marks"]>highest["marks"]:
                    highest=student

            print("\n----- HIGHEST MARKS -----")
            print("id",highest["id"])
            print("marks is :",highest["marks"])
            print("name is :",highest["name"])

    elif choice==5:

        if len(students)==0:
            print("first add student details...")

        else:
            total=0
            for students in students:
                total=total+student["marks"]
            avg=total/len(students)
            print("average of all students :",avg)

    elif choice==6:

        if len(students)==0:
            print("first add student details...")

        else:
            students.sort(
                key=lambda student :student["marks"],
                reverse=True
                )
            print("\n----- STUDENTS SORTED BY MARKS -----")
            
            for student in students:
                print(student["id"],"-",student["name"],"-",student["marks"])

    elif choice==7:

        print("thank you")
        break

    else:

        print("invalid choice entered")