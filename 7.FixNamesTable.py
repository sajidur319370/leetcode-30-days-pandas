import pandas as pd


def fix_names(users: pd.DataFrame) -> pd.DataFrame:
    users['name'] = users['name'].str[:1].str.upper() + users['name'].str[1:].str.lower()
    return users.sort_values(by='user_id')


# Total time complexity: O(n * m)
# Total space complexity: O(n * m)

data = [[1, 'aLice'], [2, 'bOB']]
users = pd.DataFrame(data, columns=['user_id', 'name']).astype({'user_id': 'Int64', 'name': 'object'})

print(fix_names(users))
