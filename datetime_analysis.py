import pandas as pd


def datetime_analysis(complete_data):

    print("\n" + "=" * 70)
    print("PHASE 8 : DATETIME ANALYSIS")
    print("=" * 70)

    # ==========================================================
    # Convert Joining_Date to Datetime
    # ==========================================================

    complete_data["Joining_Date"] = pd.to_datetime(
        complete_data["Joining_Date"]
    )

    # ==========================================================
    # Current Date
    # ==========================================================

    today = pd.Timestamp.today()

    # ==========================================================
    # Extract Date Components
    # ==========================================================

    complete_data["Joining_Year"] = (
        complete_data["Joining_Date"].dt.year
    )

    complete_data["Joining_Month"] = (
        complete_data["Joining_Date"].dt.month
    )

    complete_data["Joining_Day"] = (
        complete_data["Joining_Date"].dt.day
    )

    # ==========================================================
    # Years of Service
    # ==========================================================

    complete_data["Years_of_Service"] = (
        (today - complete_data["Joining_Date"]).dt.days // 365
    )

    # ==========================================================
    # Experience Level
    # ==========================================================

    def experience(years):

        if years < 2:
            return "Junior"

        elif years < 5:
            return "Mid-Level"

        else:
            return "Senior"

    complete_data["Experience_Level"] = (
        complete_data["Years_of_Service"].apply(experience)
    )

    # ==========================================================
    # Display Important Columns
    # ==========================================================

    print("\nEmployee Experience Report\n")

    print(
        complete_data[
            [
                "Name",
                "Joining_Date",
                "Joining_Year",
                "Years_of_Service",
                "Experience_Level"
            ]
        ]
    )

    return complete_data