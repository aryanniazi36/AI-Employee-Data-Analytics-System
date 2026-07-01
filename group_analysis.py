def group_analysis(employee_salary):

    print("\n" + "=" * 70)
    print("PHASE 6 : GROUPBY & AGGREGATION")
    print("=" * 70)

    # ==========================================================
    # Group By Gender
    # ==========================================================

    print("\nEmployees Count By Gender\n")

    gender_count = employee_salary.groupby("Gender").size()

    print(gender_count)

    # ==========================================================
    # Average Salary By Gender
    # ==========================================================

    print("\nAverage Salary By Gender\n")

    avg_salary_gender = employee_salary.groupby("Gender")["Salary"].mean()

    print(avg_salary_gender)

    # ==========================================================
    # Maximum Salary By Gender
    # ==========================================================

    print("\nMaximum Salary By Gender\n")

    max_salary_gender = employee_salary.groupby("Gender")["Salary"].max()

    print(max_salary_gender)

    # ==========================================================
    # Minimum Salary By Gender
    # ==========================================================

    print("\nMinimum Salary By Gender\n")

    min_salary_gender = employee_salary.groupby("Gender")["Salary"].min()

    print(min_salary_gender)

    # ==========================================================
    # Total Salary By Gender
    # ==========================================================

    print("\nTotal Salary By Gender\n")

    total_salary_gender = employee_salary.groupby("Gender")["Salary"].sum()

    print(total_salary_gender)

    # ==========================================================
    # Multiple Aggregations
    # ==========================================================

    print("\nMultiple Aggregations\n")

    summary = employee_salary.groupby("Gender").agg({

        "Salary": ["count", "mean", "min", "max", "sum"],

        "Bonus": ["mean", "sum"],

        "Age": ["mean"]

    })

    print(summary)

    # ==========================================================
    # Salary Level Analysis
    # ==========================================================

    print("\nSalary Level Distribution\n")

    salary_level = employee_salary.groupby("Salary_Level").size()

    print(salary_level)