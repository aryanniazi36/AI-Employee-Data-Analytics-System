def explore_data(employees, departments, salaries):

    print("\n" + "=" * 70)
    print("PHASE 2 : DATA EXPLORATION")
    print("=" * 70)

    datasets = {
        "EMPLOYEES": employees,
        "DEPARTMENTS": departments,
        "SALARIES": salaries
    }

    for name, df in datasets.items():

        print("\n" + "=" * 70)
        print(name)
        print("=" * 70)

        print("\nFirst 5 Rows")
        print(df.head())

        print("\nLast 5 Rows")
        print(df.tail())

        print("\nShape")
        print(df.shape)

        print("\nColumns")
        print(list(df.columns))

        print("\nData Types")
        print(df.dtypes)

        print("\nInformation")
        df.info()

        print("\nStatistical Summary")
        print(df.describe(include="all"))

        print("\nMissing Values")
        print(df.isnull().sum())

        print("\nDuplicate Rows")
        print(df.duplicated().sum())