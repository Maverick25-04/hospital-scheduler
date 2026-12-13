# Main menu (Member 1) - run this file
from basics import read_number
from records import (add_doctor, add_patient, show_doctors, show_patients,
                     search_appointments, appointments_by_date)
from appointments import (show_available_times, book_appointment,
                          cancel_appointment, modify_appointment)


def show_menu():
    print("\n==========================================")
    print("      HOSPITAL APPOINTMENT SCHEDULER")
    print("==========================================")
    print(" 1. Add doctor")
    print(" 2. Add patient")
    print(" 3. Display doctors (by specialization)")
    print(" 4. Display patients")
    print(" 5. Check available times for a doctor")
    print(" 6. Book appointment")
    print(" 7. Cancel appointment")
    print(" 8. Modify appointment")
    print(" 9. Search appointments (patient / doctor)")
    print("10. Appointments for a date")
    print(" 0. Exit")
    print("------------------------------------------")


def main():
    while True:
        show_menu()
        choice = read_number("Enter your choice: ", 0, 10)
        if choice == 1:
            add_doctor()
        elif choice == 2:
            add_patient()
        elif choice == 3:
            show_doctors()
        elif choice == 4:
            show_patients()
        elif choice == 5:
            show_available_times()
        elif choice == 6:
            book_appointment()
        elif choice == 7:
            cancel_appointment()
        elif choice == 8:
            modify_appointment()
        elif choice == 9:
            search_appointments()
        elif choice == 10:
            appointments_by_date()
        else:
            print("Goodbye!")
            break


main()
