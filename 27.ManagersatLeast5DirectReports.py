import pandas as pd


def find_managers(employee: pd.DataFrame) -> pd.DataFrame:
    employee_manager = employee[employee['managerId'].notna()]
    report_counts = employee_manager.groupby('managerId').size().reset_index(name='report_count')
    managers = report_counts[report_counts['report_count'] >= 5]
    result = managers.merge(employee[['id', 'name']], left_on='managerId', right_on='id')
    return result[['name']]


# Time: O(n)
# Space: O(n)

data = [[101, 'John', 'A', None], [102, 'Dan', 'A', 101], [103, 'James', 'A', 101], [104, 'Amy', 'A', 101],
        [105, 'Anne', 'A', 101], [106, 'Ron', 'B', 101]]
employee = pd.DataFrame(data, columns=['id', 'name', 'department', 'managerId']).astype(
    {'id': 'Int64', 'name': 'object', 'department': 'object', 'managerId': 'Int64'})

print(find_managers(employee))
