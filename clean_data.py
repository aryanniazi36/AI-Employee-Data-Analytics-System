import pandas as pd


def clean_data(employees, departments, salaries):

    print("\n" + "=" * 70)
    print("PHASE 3 : DATA CLEANING")
    print("=" * 70)

    # ==========================================================
    # Employees Dataset
    # ==========================================================

    print("\nCleaning Employees Dataset...")

    print("\nMissing Values Before")
    print(employees.isnull().sum())

    # Fill missing Age with average age
    employees["Age"] = employees["Age"].fillna(
        employees["Age"].mean()
    )

    # Fill missing Gender
    employees["Gender"] = employees["Gender"].fillna("Unknown")

    # Remove duplicate rows
    employees = employees.drop_duplicates()

    # Rename JoinDate column
    employees.rename(
        columns={"JoinDate": "Joining_Date"},
        inplace=True
    )

    # Replace Gender values
    employees["Gender"] = employees["Gender"].replace(
        {
            "Male": "M",
            "Female": "F"
        }
    )

    print("\nMissing Values After")
    print(employees.isnull().sum())

    print("\nDuplicate Rows")
    print(employees.duplicated().sum())

    # ==========================================================
    # Departments Dataset
    # ==========================================================

    print("\nCleaning Departments Dataset...")

    departments = departments.drop_duplicates()

    print("Duplicate Rows :", departments.duplicated().sum())

    # ==========================================================
    # Salaries Dataset
    # ==========================================================

    print("\nCleaning Salaries Dataset...")

    print("\nMissing Values Before")
    print(salaries.isnull().sum())

    salaries["Bonus"] = salaries["Bonus"].fillna(0)

    salaries = salaries.drop_duplicates()

    print("\nMissing Values After")
    print(salaries.isnull().sum())

    print("\nDuplicate Rows")
    print(salaries.duplicated().sum())

    print("\nData Cleaning Completed Successfully.")

    return employees, departments, salaries