def filter_sort(employee_salary):

    print("\n" + "=" * 70)
    print("PHASE 5 : FILTERING & SORTING")
    print("=" * 70)

    # ==========================================================
    # Employees older than 28
    # ==========================================================

    print("\nEmployees Older Than 28\n")

    older = employee_salary[
        employee_salary["Age"] > 28
    ]

    print(older)

    # ==========================================================
    # Female Employees
    # ==========================================================

    print("\nFemale Employees\n")

    females = employee_salary[
        employee_salary["Gender"] == "F"
    ]

    print(females)

    # ==========================================================
    # High Salary Employees
    # ==========================================================

    print("\nSalary Greater Than 60000\n")

    high_salary = employee_salary[
        employee_salary["Salary"] > 60000
    ]

    print(high_salary)

    # ==========================================================
    # IT Department
    # ==========================================================

    print("\nDepartment ID = 1\n")

    it_department = employee_salary[
        employee_salary["DepartmentID"] == 1
    ]

    print(it_department)

    # ==========================================================
    # Multiple Conditions
    # ==========================================================

    print("\nAge > 28 AND Salary > 60000\n")

    condition = employee_salary[
        (employee_salary["Age"] > 28) &
        (employee_salary["Salary"] > 60000)
    ]

    print(condition)

    # ==========================================================
    # Sort Salary
    # ==========================================================

    print("\nSalary Ascending\n")

    print(
        employee_salary.sort_values(
            by="Salary"
        )
    )

    print("\nSalary Descending\n")

    print(
        employee_salary.sort_values(
            by="Salary",
            ascending=False
        )
    )

    # ==========================================================
    # Top 3 Highest Salary
    # ==========================================================

    print("\nTop 3 Highest Salaries\n")

    print(

        employee_salary.sort_values(
            by="Salary",
            ascending=False
        ).head(3)

    )

    # ==========================================================
    # Select Specific Columns
    # ==========================================================

    print("\nSelected Columns\n")

    print(

        employee_salary[
            [
                "Name",
                "Salary",
                "Bonus",
                "Net_Salary"
            ]
        ]

    )