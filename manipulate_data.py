import pandas as pd


def manipulate_data(employees, salaries):

    print("\n" + "=" * 70)
    print("PHASE 4 : DATA MANIPULATION & FEATURE ENGINEERING")
    print("=" * 70)

    # ==========================================================
    # Merge employees and salaries temporarily
    # ==========================================================

    employee_salary = pd.merge(
        employees,
        salaries,
        on="EmployeeID"
    )

    # ==========================================================
    # Create New Columns
    # ==========================================================

    # Total Compensation
    employee_salary["Total_Compensation"] = (
        employee_salary["Salary"] +
        employee_salary["Bonus"]
    )

    # Tax (10%)
    employee_salary["Tax"] = (
        employee_salary["Salary"] * 0.10
    )

    # Net Salary
    employee_salary["Net_Salary"] = (
        employee_salary["Salary"] -
        employee_salary["Tax"]
    )

    # ==========================================================
    # Age Group
    # ==========================================================

    def age_group(age):

        if age < 26:
            return "Young"

        elif age <= 30:
            return "Adult"

        else:
            return "Senior"

    employee_salary["Age_Group"] = employee_salary["Age"].apply(age_group)

    # ==========================================================
    # Salary Level
    # ==========================================================

    employee_salary["Salary_Level"] = employee_salary["Salary"].apply(

        lambda salary:

        "High"
        if salary >= 70000
        else "Medium"
        if salary >= 50000
        else "Low"

    )

    # ==========================================================
    # Display Result
    # ==========================================================

    print("\nUpdated Dataset")

    print(employee_salary)

    print("\nColumns")

    print(employee_salary.columns)

    return employee_salary