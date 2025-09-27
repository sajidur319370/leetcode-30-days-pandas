import pandas as pd


def count_salary_categories(accounts: pd.DataFrame) -> pd.DataFrame:
    desired = pd.DataFrame({
        "category": ["Low Salary", "Average Salary", "High Salary"]
    })
    accounts['category'] = pd.cut(
        accounts["income"],
        bins=[float('-inf'), 19999, 50000, float('inf')],
        labels=["Low Salary", "Average Salary", "High Salary"]
    )
    original = accounts[["category"]]
    counts = original.value_counts().reset_index(name='accounts_count')
    result = desired.merge(counts, left_on="category", right_on="category").fillna(0)
    result["accounts_count"] = result["accounts_count"].astype(int)
    return result


# Time: O(n)
# Space: O(n)

data = [[3, 108939], [2, 12747], [8, 87709], [6, 91796]]
accounts = pd.DataFrame(data, columns=['account_id', 'income']).astype({'account_id': 'Int64', 'income': 'Int64'})

print(count_salary_categories(accounts))
