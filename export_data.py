import os


def export_data(complete_data):

    print("\n" + "=" * 70)
    print("PHASE 9 : EXPORT DATA")
    print("=" * 70)

    # ==========================================================
    # Create Output Folder
    # ==========================================================

    os.makedirs("output", exist_ok=True)

    # ==========================================================
    # Export Complete Dataset
    # ==========================================================

    csv_file = "output/final_employee_report.csv"

    complete_data.to_csv(
        csv_file,
        index=False
    )

    print("\nCSV File Exported Successfully")
    print(csv_file)

    # ==========================================================
    # Export Excel File
    # ==========================================================

    excel_file = "output/final_employee_report.xlsx"

    complete_data.to_excel(
        excel_file,
        index=False
    )

    print("\nExcel File Exported Successfully")
    print(excel_file)

    # ==========================================================
    # Export Department Summary
    # ==========================================================

    department_summary = complete_data.groupby(
        "Department"
    ).agg(
        Employee_Count=("EmployeeID", "count"),
        Average_Salary=("Salary", "mean"),
        Total_Salary=("Salary", "sum"),
        Average_Bonus=("Bonus", "mean")
    )

    summary_file = "output/department_summary.csv"

    department_summary.to_csv(summary_file)

    print("\nDepartment Summary Exported Successfully")
    print(summary_file)

    print("\nAll files exported successfully.")