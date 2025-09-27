import pandas as pd


def department_highest_salary(employee: pd.DataFrame, department: pd.DataFrame) -> pd.DataFrame:
    merged = employee.merge(
        department,
        left_on="departmentId",
        right_on="id",
        suffixes=("", "_dept")
    )
    max_salaries = merged.groupby("departmentId")["salary"].transform("max")
    result = merged[merged["salary"] == max_salaries]
    result = result[["name_dept", "name", "salary"]]
    result = result.rename(
        columns={
            "name_dept": "Department",
            "name": "Employee",
            "salary": "Salary"

        }
    )
    return result


# Time:O(M)
# Space: O(M)

data = [[1, 'Joe', 70000, 1], [2, 'Jim', 90000, 1], [3, 'Henry', 80000, 2], [4, 'Sam', 60000, 2], [5, 'Max', 90000, 1]]
employee = pd.DataFrame(data, columns=['id', 'name', 'salary', 'departmentId']).astype(
    {'id': 'Int64', 'name': 'object', 'salary': 'Int64', 'departmentId': 'Int64'})
data = [[1, 'IT'], [2, 'Sales']]
department = pd.DataFrame(data, columns=['id', 'name']).astype({'id': 'Int64', 'name': 'object'})

print(department_highest_salary(employee, department))
