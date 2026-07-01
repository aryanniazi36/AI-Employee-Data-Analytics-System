import pandas as pd


def merge_data(employee_salary, departments):

    print("\n" + "=" * 70)
    print("PHASE 7 : MERGE MULTIPLE DATASETS")
    print("=" * 70)

    complete_data = pd.merge(
        employee_salary,
        departments,
        on="DepartmentID",
        how="inner"
    )

    print("\nComplete Dataset")

    print(complete_data.head())

    print("\nShape")

    print(complete_data.shape)

    return complete_data