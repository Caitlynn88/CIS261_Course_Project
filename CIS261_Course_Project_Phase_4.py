# Caitlynn Harley
# CIS261
# Course Project Phase 4

import sys

USERS_FILE = "Users.txt"
DATA_FILE = "employee_data.txt"


class Login:
    def __init__(self, user_id, password, authorization):
        self.user_id = user_id
        self.password = password
        self.authorization = authorization


def load_user_ids():
    user_ids = []
    with open(USERS_FILE, "a+") as file:
        file.seek(0)
        for line in file:
            parts = line.strip().split("|")
            if parts and parts[0]:
                user_ids.append(parts[0])
    return user_ids


def create_users(user_ids):
    print("=== Create Users, passwords, and roles ===")
    with open(USERS_FILE, "a") as file:
        while True:
            user_id = input("Enter user name or 'End' to stop creating users: ").strip()
            if user_id.lower() == "end":
                break

            if user_id in user_ids:
                print("User already exists.")
                continue

            password = input("Enter password: ")

            while True:
                role = input("Enter role (Admin or User): ").strip()
                if role.lower() in ("admin", "user"):
                    role = "Admin" if role.lower() == "admin" else "User"
                    break
                print("Invalid role.")

            file.write(f"{user_id}|{password}|{role}\n")
            user_ids.append(user_id)


def display_users():
    print("\n=== User Login Information ===")
    with open(USERS_FILE, "r") as file:
        for line in file:
            user_id, pwd, role = line.strip().split("|")
            print(f"User ID: {user_id}  Password: {pwd}  Authorization: {role}")


def login():
    users = {}
    with open(USERS_FILE, "r") as file:
        for line in file:
            user_id, pwd, role = line.strip().split("|")
            users[user_id] = (pwd, role)

    print("\n=== Login ===")
    user_id = input("User ID: ").strip()

    if user_id not in users:
        print("Invalid user.")
        sys.exit()

    password = input("Password: ").strip()

    if password != users[user_id][0]:
        print("Invalid password.")
        sys.exit()

    return Login(user_id, password, users[user_id][1])


def enter_employee_data():
    with open(DATA_FILE, "a") as file:
        while True:
            name = input("Enter employee name or End: ").strip()
            if name.lower() == "end":
                break

            from_date = input("From date: ")
            to_date = input("To date: ")
            hours = float(input("Hours worked: "))
            rate = float(input("Hourly rate: "))
            tax = float(input("Tax rate: "))

            file.write(f"{from_date}|{to_date}|{name}|{hours}|{rate}|{tax}\n")


def run_report():
    choice = input("Enter FROM date or All: ").strip()
    totals = [0, 0, 0, 0, 0]

    print("\n=== Payroll Report ===")

    try:
        with open(DATA_FILE, "r") as file:
            for line in file:
                from_date, to_date, name, hours, rate, tax = line.strip().split("|")

                if choice.lower() != "all" and from_date != choice:
                    continue

                hours = float(hours)
                rate = float(rate)
                tax = float(tax)

                gross = hours * rate
                income_tax = gross * tax
                net = gross - income_tax

                print(name, gross, income_tax, net)

                totals[0] += 1
                totals[1] += hours
                totals[2] += gross
                totals[3] += income_tax
                totals[4] += net

    except FileNotFoundError:
        print("No employee data file found yet.")
        return

    print("\nTotals:", totals)


def main():
    user_ids = load_user_ids()
    create_users(user_ids)
    display_users()

    user = login()
    print("\nLogged in as:", user.user_id, user.authorization)

    if user.authorization == "Admin":
        enter_employee_data()
        run_report()
    else:
        run_report()


if __name__ == "__main__":
    main()
