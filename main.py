from load_data import load_data
from explore_data import explore_data
from clean_data import clean_data
from manipulate_data import manipulate_data
from filter_sort import filter_sort
from group_analysis import group_analysis
from merge_data import merge_data
from datetime_analysis import datetime_analysis
from export_data import export_data
from final_report import final_report

def main():

    # Phase 1
    employees, departments, salaries = load_data()

    print("=" * 70)
    print("AI EMPLOYEE DATA ANALYTICS SYSTEM")
    print("=" * 70)

    # Phase 2
    explore_data(
        employees,
        departments,
        salaries
    )

    # Phase 3
    employees, departments, salaries = clean_data(
        employees,
        departments,
        salaries
    )

    # Phase 4
    employee_salary = manipulate_data(
        employees,
        salaries
    )

    # Phase 5
    filter_sort(employee_salary)

    # Phase 6
    group_analysis(employee_salary)

    # Phase 7
    complete_data = merge_data(
    employee_salary,
    departments
)
    
    # Phase 8
    complete_data = datetime_analysis(
    complete_data
)
    # Phase 9
    export_data(
    complete_data
)
    # Phase 10
    final_report(
    complete_data
)

if __name__ == "__main__":
    main()