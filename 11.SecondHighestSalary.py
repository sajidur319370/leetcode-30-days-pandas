import pandas as pd


def second_highest_salary(employee: pd.DataFrame) -> pd.DataFrame:
    distinct_salaries = employee.salary.drop_duplicates()
    distinct_salaries = distinct_salaries.sort_values(ascending=False).reset_index(drop=True)
    result = distinct_salaries.iloc[1]
    if len(distinct_salaries) >= 2:
        return pd.DataFrame({"SecondHighestSalary": [result]})
    else:
        return pd.DataFrame({"SecondHighestSalary": [None]})


# Time:O(M+K*logK)
# Space:O(K)


data = [[1, 100], [2, 200], [3, 300]]
employee = pd.DataFrame(data, columns=['id', 'salary']).astype({'id': 'int64', 'salary': 'int64'})

print(second_highest_salary(employee))
