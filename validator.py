import csv
import logging
import os

# -------------------------------------------------
# Logging Configuration
# -------------------------------------------------

logging.basicConfig(
    filename="validation_errors.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# -------------------------------------------------
# Expected CSV Schema
# -------------------------------------------------

SCHEMA = {
    "EmployeeID": int,
    "Name": str,
    "Age": int,
    "Department": str,
    "Email": str,
    "Password": str
}

REQUIRED_COLUMNS = list(SCHEMA.keys())

SENSITIVE_FIELDS = ["Password"]


# -------------------------------------------------
# Function to Validate Data Types
# -------------------------------------------------

def validate_type(value, expected_type):

    try:
        if expected_type == int:
            int(value)
        elif expected_type == str:
            str(value)

        return True

    except ValueError:
        return False


# -------------------------------------------------
# Main Validation Function
# -------------------------------------------------

def validate_csv(filename):

    valid_rows = 0
    rejected_rows = 0

    with open(filename, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        # Check Header
        if reader.fieldnames != REQUIRED_COLUMNS:
            print("Invalid CSV Header")
            return

        row_number = 1

        for row in reader:

            row_number += 1

            reject = False

            # Check Number of Columns
            if len(row) != len(REQUIRED_COLUMNS):

                logging.error(
                    f"Row {row_number}: Incorrect number of columns."
                )

                rejected_rows += 1
                continue

            # Validate Each Field
            for field, expected_type in SCHEMA.items():

                value = row[field]

                # Missing Field
                if value.strip() == "":

                    logging.error(
                        f"Row {row_number}: Missing value in field '{field}'."
                    )

                    reject = True
                    break

                # Wrong Data Type
                if not validate_type(value, expected_type):

                    logging.error(
                        f"Row {row_number}: Invalid data type in field '{field}'."
                    )

                    reject = True
                    break

            if reject:
                rejected_rows += 1
                continue

            valid_rows += 1

    print("\nCSV Validation Completed")
    print("----------------------------")
    print("Valid Rows   :", valid_rows)
    print("Rejected Rows:", rejected_rows)
    print("Log File     : validation_errors.log")


# -------------------------------------------------
# Sample CSV Generator
# -------------------------------------------------

def create_sample_csv():

    if os.path.exists("sample_data.csv"):
        return

    with open("sample_data.csv", "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([
            "EmployeeID",
            "Name",
            "Age",
            "Department",
            "Email",
            "Password"
        ])

        # Valid Row
        writer.writerow([
            101,
            "Ali Khan",
            24,
            "AI",
            "ali@arzens.com",
            "Secret123"
        ])

        # Invalid Age
        writer.writerow([
            102,
            "Ahmed",
            "Twenty",
            "Security",
            "ahmed@arzens.com",
            "Password321"
        ])

        # Missing Name
        writer.writerow([
            103,
            "",
            27,
            "Automation",
            "usman@arzens.com",
            "MyPassword"
        ])

        # Valid Row
        writer.writerow([
            104,
            "Ayesha",
            22,
            "Research",
            "ayesha@arzens.com",
            "HiddenPass"
        ])

        # Missing Department
        writer.writerow([
            105,
            "Hamza",
            25,
            "",
            "hamza@arzens.com",
            "Token123456"
        ])


# -------------------------------------------------
# Entry Point
# -------------------------------------------------

if __name__ == "__main__":

    create_sample_csv()

    validate_csv("sample_data.csv")
