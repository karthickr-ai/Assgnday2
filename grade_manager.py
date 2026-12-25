"""Student grade manager: add students, show grades and class statistics."""

# Students are stored as a list of dicts: it keeps entry order and allows
# two students with the same name, told apart by their row number.

MAX_NAME_LENGTH = 20


def get_grade(mark):
    """Return the letter grade for a mark. Boundaries are inclusive."""
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "E"


def read_mark():
    """Ask until the user types a number from 1 to 100."""
    while True:
        text = input("Mark (1-100): ").strip()
        try:
            mark = float(text)
        except ValueError:
            print("Please enter a number.")
            continue
        if 1 <= mark <= 100:
            return mark
        print("Mark must be between 1 and 100.")


def read_name():
    """Ask until the user types a valid name."""
    while True:
        name = " ".join(input("Name: ").split())  # trims extra spaces
        if not name:
            print("Name cannot be blank.")
        elif len(name) > MAX_NAME_LENGTH:
            print(f"Name must be {MAX_NAME_LENGTH} characters or fewer.")
        elif any(ch.isdigit() for ch in name):
            print("Name cannot contain numbers.")
        elif not name[0].isalpha() or not all(ch.isalpha() or ch in " .'-" for ch in name):
            print("Name cannot contain special characters.")
        else:
            return name


def add_student(students):
    """Add one student, confirming first if the name already exists."""
    name = read_name()
    matches = [s for s in students if s["name"].lower() == name.lower()]

    if matches:
        marks = ", ".join(f"{s['mark']:g}" for s in matches)
        print(f"A student named {name} already exists (mark {marks}).")
        while True:
            answer = input(f"Add another {name}? (y/n): ").strip().lower()
            if answer in ("y", "n"):
                break
            print("Please type y or n.")
        if answer == "n":
            print("Not added.")
            return

    mark = read_mark()
    students.append({"name": name, "mark": mark})
    print(f"Added {name}.")


def show_students(students):
    """Print the table, class average, highest and lowest mark."""
    if not students:
        print("No students yet.")
        return

    print(f"\n{'No.':<5}{'Name':<22}{'Mark':>6}  Grade")
    print("-" * 40)
    for number, s in enumerate(students, start=1):
        print(f"{number:<5}{s['name']:<22}{s['mark']:>6g}  {get_grade(s['mark'])}")
    print("-" * 40)

    marks = [s["mark"] for s in students]
    print(f"Class average: {sum(marks) / len(marks):.2f}")

    for label, target in (("Highest", max(marks)), ("Lowest", min(marks))):
        names = ", ".join(
            f"{s['name']} (No. {n})"
            for n, s in enumerate(students, start=1)
            if s["mark"] == target
        )
        print(f"{label}: {target:g} - {names}")


def main():
    """Run the menu until the user quits."""
    students = []
    try:
        while True:
            print("\n1. add   2. show   3. quit")
            choice = input("Choose: ").strip().lower()
            if choice in ("1", "add"):
                add_student(students)
            elif choice in ("2", "show"):
                show_students(students)
            elif choice in ("3", "quit"):
                break
            else:
                print("Please type 1, 2, 3, add, show or quit.")
    except (KeyboardInterrupt, EOFError):
        print()  # Ctrl+C or end of input: exit without a traceback
    print("Goodbye!")


if __name__ == "__main__":
    main()