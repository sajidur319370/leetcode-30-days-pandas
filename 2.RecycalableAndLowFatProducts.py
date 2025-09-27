import pandas as pd


def find_products(products: pd.DataFrame) -> pd.DataFrame:
    c1 = products['low_fats'] == 'Y'
    c2 = products['recyclable'] == 'Y'
    res = products[c1 & c2]
    return res[['product_id']]


# Time Complexity: O(n)
# Space Complexity: O(n)


data = [['0', 'Y', 'N'], ['1', 'Y', 'Y'], ['2', 'N', 'Y'], ['3', 'Y', 'Y'], ['4', 'N', 'N']]
products = pd.DataFrame(data, columns=['product_id', 'low_fats', 'recyclable']).astype(
    {'product_id': 'int64', 'low_fats': 'category', 'recyclable': 'category'})
print(find_products(products))
