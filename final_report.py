def final_report(complete_data):

    print("\n" + "=" * 70)
    print("PHASE 10 : FINAL AI ANALYTICS REPORT")
    print("=" * 70)

    # ==========================================================
    # Basic Statistics
    # ==========================================================

    total_employees = len(complete_data)

    average_salary = complete_data["Salary"].mean()

    highest_salary = complete_data["Salary"].max()

    lowest_salary = complete_data["Salary"].min()

    total_salary = complete_data["Salary"].sum()

    average_bonus = complete_data["Bonus"].mean()

    # ==========================================================
    # Employee Information
    # ==========================================================

    highest_paid = complete_data.loc[
        complete_data["Salary"].idxmax()
    ]

    lowest_paid = complete_data.loc[
        complete_data["Salary"].idxmin()
    ]

    # ==========================================================
    # Department Statistics
    # ==========================================================

    department_count = complete_data["Department"].value_counts()

    gender_count = complete_data["Gender"].value_counts()

    salary_level_count = complete_data["Salary_Level"].value_counts()

    experience_count = complete_data["Experience_Level"].value_counts()

    # ==========================================================
    # Print Report
    # ==========================================================

    print("\nGENERAL INFORMATION")
    print("-" * 70)

    print(f"Total Employees      : {total_employees}")
    print(f"Average Salary       : {average_salary:.2f}")
    print(f"Highest Salary       : {highest_salary}")
    print(f"Lowest Salary        : {lowest_salary}")
    print(f"Total Salary Paid    : {total_salary}")
    print(f"Average Bonus        : {average_bonus:.2f}")

    print("\nHIGHEST PAID EMPLOYEE")
    print("-" * 70)

    print(highest_paid)

    print("\nLOWEST PAID EMPLOYEE")
    print("-" * 70)

    print(lowest_paid)

    print("\nEMPLOYEES BY DEPARTMENT")
    print("-" * 70)

    print(department_count)

    print("\nEMPLOYEES BY GENDER")
    print("-" * 70)

    print(gender_count)

    print("\nSALARY LEVEL DISTRIBUTION")
    print("-" * 70)

    print(salary_level_count)

    print("\nEXPERIENCE LEVEL DISTRIBUTION")
    print("-" * 70)

    print(experience_count)

    print("\n" + "=" * 70)
    print("PROJECT COMPLETED SUCCESSFULLY")
    print("=" * 70)