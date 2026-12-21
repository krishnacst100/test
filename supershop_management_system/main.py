from add import add_student
from data import students_dic,DEFAULT_MESSAGE,find_student,get_student_identity
from delete import delete_student
from department import show_departments
from report import generate_report
from search import search_student
from show import display_students
from update import update_marks
# MAIN FUNCTION: Menu-driven program
def main():
    while True:
        print("\n" + "=" * 35)
        print("   STUDENT MANAGEMENT SYSTEM")
        print("=" * 35)
        print("1. Add product")
        print("2. Search productt")
        print("3. Update product")
        print("4. Delete product")
        print("5. Display All product")
        print("6. Show Categories")
        print("7. Generate product Report")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            search_student()
        elif choice == "3":
            update_marks()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            display_students()
        elif choice == "6":
            show_departments()
        elif choice == "7":
            generate_report()
        elif choice == "0":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid option. Please try again.")


# Start the program
if __name__ == "__main__":
    main()