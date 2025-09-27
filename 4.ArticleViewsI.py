import pandas as pd


def article_views(views: pd.DataFrame) -> pd.DataFrame:
    result = views.loc[views['author_id'] == views['viewer_id']]
    result = result[['author_id']].drop_duplicates()
    result = result.sort_values(by='author_id', ascending=True)
    result = result.reset_index(drop=True)
    result = result.rename(columns={'author_id': 'id'})
    return result


# Time: O(n + k log k)
# Space: O(n + k) ≈ O(n)

data = [[1, 3, 5, '2019-08-01'], [1, 3, 6, '2019-08-02'], [2, 7, 7, '2019-08-01'], [2, 7, 6, '2019-08-02'],
        [4, 7, 1, '2019-07-22'], [3, 4, 4, '2019-07-21'], [3, 4, 4, '2019-07-21']]
views = pd.DataFrame(data, columns=['article_id', 'author_id', 'viewer_id', 'view_date']).astype(
    {'article_id': 'Int64', 'author_id': 'Int64', 'viewer_id': 'Int64', 'view_date': 'datetime64[ns]'})

print(article_views(views))
