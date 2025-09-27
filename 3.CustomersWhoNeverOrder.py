import pandas as pd


def find_customers(customers: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    ordered_ids = set(orders['customerId'])
    result = customers.loc[~customers['id'].isin(ordered_ids)]
    result = result[["name"]].rename(columns={"name": "Customers"})
    return result


# Time Complexity: O(n + m)
# Space Complexity: O(n + m)

data = [[1, 'Joe'], [2, 'Henry'], [3, 'Sam'], [4, 'Max']]
customers = pd.DataFrame(data, columns=['id', 'name']).astype({'id': 'Int64', 'name': 'object'})
data = [[1, 3], [2, 1]]
orders = pd.DataFrame(data, columns=['id', 'customerId']).astype({'id': 'Int64', 'customerId': 'Int64'})

print(find_customers(customers, orders))
