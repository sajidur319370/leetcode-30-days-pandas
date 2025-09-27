import pandas as pd


def calculate_special_bonus(employees: pd.DataFrame) -> pd.DataFrame:
    c1 = employees['employee_id'] % 2 == 1
    c2 = ~employees['name'].str.startswith('M')
    employees['bonus'] = employees['salary'].where(c1 & c2, 0)
    result = employees[['employee_id', 'bonus']].sort_values('employee_id')
    result = result.reset_index(drop=True)
    return result


# Time Complexity: O(n log n)
# Space Complexity: O(n)

data = [[2, 'Meir', 3000], [3, 'Michael', 3800], [7, 'Addilyn', 7400], [8, 'Juan', 6100], [9, 'Kannon', 7700]]
employees = pd.DataFrame(data, columns=['employee_id', 'name', 'salary']).astype(
    {'employee_id': 'int64', 'name': 'object', 'salary': 'int64'})

print(calculate_special_bonus(employees))
