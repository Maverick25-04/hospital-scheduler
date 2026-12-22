from datetime import datetime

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
    if year < 1:                      # new line
        return False 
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
