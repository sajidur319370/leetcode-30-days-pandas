import pandas as pd


def nth_highest_salary(employee: pd.DataFrame, N: int) -> pd.DataFrame:
    distinct_salaries = employee.salary.drop_duplicates()
    distinct_salaries = distinct_salaries.sort_values(ascending=False).reset_index(drop=True)
    if 1 <= N <= len(distinct_salaries):
        result = distinct_salaries.iloc[N - 1]
        return pd.DataFrame({f"getNthHighestSalary({N})": [result]})

    else:
        return pd.DataFrame({f"getNthHighestSalary({N})": [None]})


# Time:O(M+K*logK)
# Space:O(K)

data = [[1, 100], [2, 200], [3, 300]]
employee = pd.DataFrame(data, columns=['id', 'salary']).astype({'id': 'Int64', 'salary': 'Int64'})

print(nth_highest_salary(employee, 2))
print(nth_highest_salary(employee, 1))
print(nth_highest_salary(employee, 4))
print(nth_highest_salary(employee, -1))
