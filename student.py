# Student Performance Analyzer

def add_students():
    students = []
    n = int(input("Enter number of students: "))

    for i in range(n):
        name = input(f"Enter name of student {i+1}: ")
        marks = int(input(f"Enter marks of {name}: "))
        students.append((name, marks))

    return students


def calculate_average(students):
    total = sum(marks for _, marks in students)
    return total / len(students)


def find_topper(students):
    return max(students, key=lambda x: x[1])


def sort_students(students):
    return sorted(students, key=lambda x: x[1], reverse=True)


def grade_distribution(students):
    grades = {"A": 0, "B": 0, "C": 0, "D": 0}

    for _, marks in students:
        if marks >= 85:
            grades["A"] += 1
        elif marks >= 70:
            grades["B"] += 1
        elif marks >= 50:
            grades["C"] += 1
        else:
            grades["D"] += 1

    return grades


def main():
    students = add_students()

    avg = calculate_average(students)
    topper = find_topper(students)
    sorted_list = sort_students(students)
    grades = grade_distribution(students)

    print("\n--- Student Performance Summary ---")
    print(f"Average Marks: {avg:.2f}")
    print(f"Topper: {topper[0]} with {topper[1]} marks")

    print("\nStudents Sorted by Marks:")
    for name, marks in sorted_list:
        print(name, "-", marks)

    print("\nGrade Distribution:")
    for grade, count in grades.items():
        print(f"{grade}: {count} students")


if __name__ == "__main__":
    main()