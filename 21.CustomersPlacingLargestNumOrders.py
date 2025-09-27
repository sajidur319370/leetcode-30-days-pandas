import pandas as pd


def largest_orders(orders: pd.DataFrame) -> pd.DataFrame:
    result = orders.groupby('customer_number', as_index=False)['order_number'].count()
    result = result[result['order_number'] == result['order_number'].max()].reset_index(drop=True)
    result = pd.DataFrame(result)
    return result[['customer_number']]


# Overall Time Complexity: O(n)
# Overall Space Complexity: O(c)

data = [[1, 1], [2, 2], [3, 3], [4, 3]]
orders = pd.DataFrame(data, columns=['order_number', 'customer_number']).astype(
    {'order_number': 'Int64', 'customer_number': 'Int64'})
print(largest_orders(orders))
