from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

students = [
    {"id": 101, "name": "Rahul", "marks": 90},
    {"id": 102, "name": "Priya", "marks": 95},
]


def get_highest_student():
    if not students:
        return None
    highest = students[0]
    for student in students:
        if student["marks"] > highest["marks"]:
            highest = student
    return highest


def get_average_marks():
    if not students:
        return None
    total = sum(student["marks"] for student in students)
    return total / len(students)


@app.route("/")
def index():
    return render_template("index.html", students=students, message=None, mode="all")


@app.route("/add", methods=["POST"])
def add_student():
    student_id = request.form.get("id", type=int)
    name = request.form.get("name", "").strip()
    marks = request.form.get("marks", type=int)

    if not student_id or not name or marks is None:
        return render_template(
            "index.html",
            students=students,
            message="Please enter valid ID, name, and marks.",
            mode="all",
        )

    student = {"id": student_id, "name": name, "marks": marks}
    students.append(student)

    return redirect(url_for("index"))


@app.route("/search")
def search_student():
    search_id = request.args.get("search_id", type=int)
    if search_id is None:
        return render_template(
            "index.html",
            students=students,
            message="Enter a student ID to search.",
            mode="all",
        )

    found = [student for student in students if student["id"] == search_id]
    if not found:
        return render_template(
            "index.html",
            students=[],
            message="Student not found. Add students first or try a different ID.",
            mode="search",
        )

    return render_template(
        "index.html",
        students=found,
        message=f"Search results for ID {search_id}.",
        mode="search",
    )


@app.route("/highest")
def highest_marks():
    highest = get_highest_student()
    if not highest:
        return render_template(
            "index.html",
            students=[],
            message="No students available. Add students first.",
            mode="highest",
        )

    return render_template(
        "index.html",
        students=[highest],
        message="Student with highest marks.",
        mode="highest",
    )


@app.route("/average")
def average_marks():
    average = get_average_marks()
    if average is None:
        return render_template(
            "index.html",
            students=students,
            message="No students available. Add students first.",
            mode="average",
        )

    return render_template(
        "index.html",
        students=students,
        message=f"Average marks: {average:.2f}",
        mode="average",
    )


@app.route("/sort")
def sort_by_marks():
    if not students:
        return render_template(
            "index.html",
            students=[],
            message="No students available. Add students first.",
            mode="sort",
        )

    sorted_students = sorted(students, key=lambda student: student["marks"], reverse=True)
    return render_template(
        "index.html",
        students=sorted_students,
        message="Students sorted by marks (highest first).",
        mode="sort",
    )


if __name__ == "__main__":
    app.run(debug=True)
