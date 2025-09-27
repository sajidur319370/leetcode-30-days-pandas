import pandas as pd


def find_classes(courses: pd.DataFrame) -> pd.DataFrame:
    result = courses.groupby('class', as_index=False).count()
    result = result[result['student'] >= 5].reset_index(drop=True)
    return result[['class']]


# Overall Time Complexity: O(n)
# Overall Space Complexity: O(c)

data = [['A', 'Math'], ['B', 'English'], ['C', 'Math'], ['D', 'Biology'], ['E', 'Math'], ['F', 'Computer'],
        ['G', 'Math'], ['H', 'Math'], ['I', 'Math']]
courses = pd.DataFrame(data, columns=['student', 'class']).astype({'student': 'object', 'class': 'object'})

print(find_classes(courses))
