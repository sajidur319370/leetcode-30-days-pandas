import pandas as pd


def invalid_tweets(tweets: pd.DataFrame) -> pd.DataFrame:
    result = tweets.loc[tweets['content'].str.len() > 15, ['tweet_id']]
    return result


# Time Complexity: O(n·m) — dominated by computing string lengths.
# Space Complexity: O(n + k) ≈ O(n)

data = [[1, 'Let us Code'], [2, 'More than fifteen chars are here!']]
tweets = pd.DataFrame(data, columns=['tweet_id', 'content']).astype({'tweet_id': 'Int64', 'content': 'object'})

print(invalid_tweets(tweets))
