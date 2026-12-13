from basics import (doctors, patients, appointments, read_text, read_number,
                    read_date, find_doctor, find_patient, print_appointment_list)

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
