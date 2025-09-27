import pandas as pd


def total_time(employees: pd.DataFrame) -> pd.DataFrame:
    employees['total_time'] = employees['out_time'] - employees['in_time']
    result = employees.groupby(['emp_id', 'event_day'], as_index=False)['total_time'].sum()
    result = pd.DataFrame(result).rename(columns={'event_day': 'day'})
    return result[['day', 'emp_id', 'total_time']]


# Time: O(N*LogN)
# Space: O(N+G)

data = [['1', '2020-11-28', '4', '32'], ['1', '2020-11-28', '55', '200'], ['1', '2020-12-3', '1', '42'],
        ['2', '2020-11-28', '3', '33'], ['2', '2020-12-9', '47', '74']]
employees = pd.DataFrame(data, columns=['emp_id', 'event_day', 'in_time', 'out_time']).astype(
    {'emp_id': 'Int64', 'event_day': 'datetime64[ns]', 'in_time': 'Int64', 'out_time': 'Int64'})

print(total_time(employees))
