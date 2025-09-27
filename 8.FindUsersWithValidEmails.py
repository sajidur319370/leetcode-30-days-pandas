import pandas as pd


def valid_emails(users: pd.DataFrame) -> pd.DataFrame:
    pattern = r'^[A-Za-z][A-Za-z0-9._-]*@leetcode\.com$'
    c1 = users['mail'].str.match(pattern)
    c2 = users['mail'].str.endswith('com')
    result = users[c1 & c2]
    return result


# Time:O(n*m)
# Space: O(n+k)

data = [[1, 'Winston', 'winston@leetcode.com'], [2, 'Jonathan', 'jonathanisgreat'],
        [3, 'Annabelle', 'bella-@leetcode.com'], [4, 'Sally', 'sally.come@leetcode.com'],
        [5, 'Marwan', 'quarz#2020@leetcode.com'], [6, 'David', 'david69@gmail.com'],
        [7, 'Shapiro', '.shapo@leetcode.com']]
users = pd.DataFrame(data, columns=['user_id', 'name', 'mail']).astype(
    {'user_id': 'int64', 'name': 'object', 'mail': 'object'})

print(valid_emails(users))
