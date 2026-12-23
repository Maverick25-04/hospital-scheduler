# Hospital Appointment Scheduler (menu driven)
from datetime import datetime


# ============================================================
# Data, input checks and helper functions
# ============================================================
doctors = []        # each item: {"id", "name", "specialization"}
patients = []       # each item: {"id", "name", "age", "contact"}
appointments = []   # each item: {"id", "doctor_id", "patient_id", "date", "time", "status"}

SLOTS = []
for hour in range(9, 17):
    SLOTS.append(f"{hour:02d}:00")
    SLOTS.append(f"{hour:02d}:30")


# ---------- Input helpers ----------
def read_text(prompt):
    while True:
        value = input(prompt).strip()
        if value != "":
            return value
        print("  Input cannot be empty.")


def read_number(prompt, low, high):
    while True:
        value = input(prompt).strip()
        if value.isdigit() and low <= int(value) <= high:
            return int(value)
        print(f"  Enter a whole number between {low} and {high}.")


def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


def is_valid_date(text):
    """Checks DD-MM-YYYY format and that the date really exists."""
    parts = text.split("-")
    if len(parts) != 3:
        return False
    day, month, year = parts
    if not (day.isdigit() and month.isdigit() and year.isdigit()):
        return False
    if len(day) != 2 or len(month) != 2 or len(year) != 4:
        return False
    day, month, year = int(day), int(month), int(year)
    if month < 1 or month > 12:
        return False
    days_in_month = [31, 29 if is_leap(year) else 28, 31, 30, 31, 30,
                     31, 31, 30, 31, 30, 31]
    return 1 <= day <= days_in_month[month - 1]


def read_date(prompt="Date (DD-MM-YYYY): "):
    while True:
        text = input(prompt).strip()
        if is_valid_date(text):
            return text
        print("  Invalid date. Use DD-MM-YYYY, for example 25-12-2026.")


def read_time(prompt="Time (HH:MM, 24-hour): "):
    while True:
        text = input(prompt).strip()
        if text in SLOTS:
            return text
        print("  Invalid time. Slots are every 30 minutes, 09:00 to 16:30 (e.g. 14:30).")


# ---------- Lookup helpers ----------
def find_doctor(doctor_id):
    for d in doctors:
        if d["id"] == doctor_id:
            return d
    return None


def find_patient(patient_id):
    for p in patients:
        if p["id"] == patient_id:
            return p
    return None


def find_appointment(appt_id):
    for a in appointments:
        if a["id"] == appt_id and a["status"] == "Booked":
            return a
    return None


def sort_key(appt):
    # Turns DD-MM-YYYY into YYYYMMDD so dates sort correctly, then adds time
    day, month, year = appt["date"].split("-")
    return year + month + day + appt["time"]


def is_past(date, time):
    now = datetime.now().strftime("%Y%m%d%H:%M")
    return sort_key({"date": date, "time": time}) <= now


# ---------- Display helpers ----------
def print_appointment(a):
    d = find_doctor(a["doctor_id"])
    p = find_patient(a["patient_id"])
    print(f"  ID: {a['id']:<3} | {a['date']} {a['time']} | Patient: {p['name']:<15} "
          f"| Dr. {d['name']} ({d['specialization']})")


def print_appointment_list(items):
    if len(items) == 0:
        print("  No appointments found.")
        return
    for a in sorted(items, key=sort_key):
        print_appointment(a)


# ============================================================
# Doctors, patients and search
# ============================================================
patient_count = 0

def add_doctor():
    print("\n--- Add Doctor ---")
    doctor_id = read_text("Doctor ID: ").upper()
    if find_doctor(doctor_id) is not None:
        print("  A doctor with this ID already exists.")
        return
    name = read_text("Doctor name: ")
    spec = read_text("Specialization: ").title()
    doctors.append({"id": doctor_id, "name": name, "specialization": spec})
    print(f"  Doctor {name} ({spec}) added with ID {doctor_id}.")

def add_patient():
    global patient_count
    print("\n--- Add Patient ---")
    name = read_text("Patient name: ")
    age = read_number("Age: ", 0, 120)
    while True:
        contact = read_text("Contact number: ")
        if contact.isdigit() and 7 <= len(contact) <= 15:
            break
        print("  Enter digits only (7 to 15 digits).")
    patient_count += 1
    patient_id = f"P{patient_count:03d}"
    patients.append({"id": patient_id, "name": name, "age": age, "contact": contact})
    print(f"  Patient registered. Patient ID: {patient_id}")


def show_doctors():
    print("\n--- Doctors by Specialization ---")
    if len(doctors) == 0:
        print("  No doctors added yet.")
        return
    # collect the distinct specializations
    specs = []
    for d in doctors:
        if d["specialization"] not in specs:
            specs.append(d["specialization"])
    specs.sort()
    for s in specs:
        print(f"\n  {s}")
        for d in doctors:
            if d["specialization"] == s:
                print(f"    {d['id']:<8} Dr. {d['name']}")


def show_patients():
    print("\n--- Patients ---")
    if len(patients) == 0:
        print("  No patients registered yet.")
        return
    for p in patients:
        print(f"  {p['id']}  {p['name']:<15} Age: {p['age']:<3} Contact: {p['contact']}")

def search_appointments():
    print("\n--- Search Appointments ---")
    print("  1. By patient name")
    print("  2. By doctor name")
    choice = read_number("  Choose: ", 1, 2)
    term = read_text("Enter name (full or partial): ").lower()

    results = []
    for a in appointments:
        if a["status"] != "Booked":
            continue
        if choice == 1:
            name = find_patient(a["patient_id"])["name"]
        else:
            name = find_doctor(a["doctor_id"])["name"]
        if term in name.lower():
            results.append(a)
    print()
    print_appointment_list(results)


def appointments_by_date():
    print("\n--- Appointments by Date ---")
    date = read_date()
    results = []
    for a in appointments:
        if a["status"] == "Booked" and a["date"] == date:
            results.append(a)
    print(f"\n  Appointments on {date}:")
    print_appointment_list(results)


# ============================================================
# Free times, booking, cancelling and modifying
# ============================================================
appointment_count = 0


# ---------- Past date check ----------
def read_future_date(prompt="Date (DD-MM-YYYY): "):
    while True:
        text = read_date(prompt)
        if datetime.strptime(text, "%d-%m-%Y").date() >= datetime.today().date():
            return text
        print("  Past dates are not allowed.")


# ---------- Conflict checking ----------
def doctor_is_busy(doctor_id, date, time, skip_id=""):
    for a in appointments:
        if (a["status"] == "Booked" and a["id"] != skip_id
                and a["doctor_id"] == doctor_id
                and a["date"] == date and a["time"] == time):
            return True
    return False


def patient_is_busy(patient_id, date, time, skip_id=""):
    for a in appointments:
        if (a["status"] == "Booked" and a["id"] != skip_id
                and a["patient_id"] == patient_id
                and a["date"] == date and a["time"] == time):
            return True
    return False


def free_slots(doctor_id, date, skip_id=""):
    free = []
    for t in SLOTS:
        if not is_past(date, t) and not doctor_is_busy(doctor_id, date, t, skip_id):
            free.append(t)
    return free


# ---------- Menu functions ----------
def show_available_times():
    print("\n--- Available Times ---")
    if len(doctors) == 0:
        print("  No doctors added yet.")
        return
    doctor_id = read_text("Doctor ID: ").upper()
    doctor = find_doctor(doctor_id)
    if doctor is None:
        print("  Doctor not found.")
        return
    date = read_date()
    free = free_slots(doctor_id, date)
    print(f"\n  Free times for Dr. {doctor['name']} on {date}:")
    if len(free) == 0:
        print("  Fully booked.")
    else:
        print("  " + "  ".join(free))


def book_appointment():
    global appointment_count
    print("\n--- Book Appointment ---")
    if len(doctors) == 0 or len(patients) == 0:
        print("  Add at least one doctor and one patient first.")
        return

    show_doctors()
    print()
    doctor_id = read_text("Doctor ID: ").upper()
    doctor = find_doctor(doctor_id)
    if doctor is None:
        print("  Doctor not found.")
        return

    patient_id = read_text("Patient ID (e.g. P001): ").upper()
    if find_patient(patient_id) is None:
        print("  Patient not found. Register the patient first.")
        return

    date = read_future_date()
    free = free_slots(doctor_id, date)
    if len(free) == 0:
        print("  No free slots for this doctor on that date.")
        return
    print(f"\n  Available times for Dr. {doctor['name']} on {date}:")
    print("  " + "  ".join(free))

    time = read_time()
    if is_past(date, time):
        print("  That time has already passed. Choose a future time.")
        return
    if doctor_is_busy(doctor_id, date, time):
        print(f"  Conflict: Dr. {doctor['name']} already has an appointment at {time} on {date}.")
        return
    if patient_is_busy(patient_id, date, time):
        print("  Conflict: this patient already has another appointment at that time.")
        return

    appointment_count += 1
    appt = {"id": str(appointment_count), "doctor_id": doctor_id,
            "patient_id": patient_id, "date": date, "time": time,
            "status": "Booked"}
    appointments.append(appt)
    print("\n  APPOINTMENT CONFIRMED")
    print_appointment(appt)


def cancel_appointment():
    print("\n--- Cancel Appointment ---")
    appt = find_appointment(read_text("Appointment ID: "))
    if appt is None:
        print("  No active appointment with that ID.")
        return
    print_appointment(appt)
    answer = input("  Cancel this appointment? (y/n): ").strip().lower()
    if answer == "y":
        appt["status"] = "Cancelled"
        print("  Appointment cancelled. The time slot is free again.")
    else:
        print("  Cancellation aborted.")


def modify_appointment():
    print("\n--- Modify Appointment ---")
    appt = find_appointment(read_text("Appointment ID: "))
    if appt is None:
        print("  No active appointment with that ID.")
        return
    print_appointment(appt)

    print("\n  1. Change date and time")
    print("  2. Change doctor")
    print("  3. Back")
    choice = read_number("  Choose: ", 1, 3)
    if choice == 3:
        return

    new_doctor = appt["doctor_id"]
    new_date = appt["date"]

    if choice == 2:
        show_doctors()
        print()
        new_doctor = read_text("New Doctor ID: ").upper()
        if find_doctor(new_doctor) is None:
            print("  Doctor not found.")
            return
    else:
        new_date = read_future_date("New date (DD-MM-YYYY): ")

    free = free_slots(new_doctor, new_date, appt["id"])
    if len(free) == 0:
        print("  No free slots for that doctor on that date.")
        return
    print(f"  Available times on {new_date}: " + "  ".join(free))
    new_time = read_time("New time (HH:MM): ")
    if is_past(new_date, new_time):
        print("  That time has already passed. No changes made.")
        return

    if doctor_is_busy(new_doctor, new_date, new_time, appt["id"]):
        print("  Conflict: the doctor is already booked then. No changes made.")
        return
    if patient_is_busy(appt["patient_id"], new_date, new_time, appt["id"]):
        print("  Conflict: the patient has another appointment then. No changes made.")
        return

    appt["doctor_id"] = new_doctor
    appt["date"] = new_date
    appt["time"] = new_time
    print("\n  APPOINTMENT MODIFIED")
    print_appointment(appt)


# ============================================================
# Main menu
# ============================================================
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
