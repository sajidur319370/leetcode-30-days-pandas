import pandas as pd


def count_unique_subjects(teacher: pd.DataFrame) -> pd.DataFrame:
    result = teacher.groupby(['teacher_id', 'subject_id'], as_index=False).first()
    result = result.groupby('teacher_id', as_index=False)['subject_id'].count()
    result = pd.DataFrame(result)
    result.rename(columns={"subject_id": 'cnt'}, inplace=True)
    return result


# Time complexity = O(n)
# Space complexity = O(k)

data = [[1, 2, 3], [1, 2, 4], [1, 3, 3], [2, 1, 1], [2, 2, 1], [2, 3, 1], [2, 4, 1]]
teacher = pd.DataFrame(data, columns=['teacher_id', 'subject_id', 'dept_id']).astype(
    {'teacher_id': 'Int64', 'subject_id': 'Int64', 'dept_id': 'Int64'})

print(count_unique_subjects(teacher))
