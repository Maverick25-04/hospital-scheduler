# Part 3 (Member 3): availability, booking, cancelling, modifying
from basics import (doctors, patients, appointments, SLOTS, read_text, read_number,
                    read_date, read_time, find_doctor, find_patient,
                    find_appointment, print_appointment, is_past)
from records import show_doctors
from datetime import datetime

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
