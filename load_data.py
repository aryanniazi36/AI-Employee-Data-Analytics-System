import pandas as pd


def load_data():
    """Load all CSV datasets."""

    employees = pd.read_csv("data/employees.csv")
    departments = pd.read_csv("data/departments.csv")
    salaries = pd.read_csv("data/salaries.csv")

    return employees, departments, salaries