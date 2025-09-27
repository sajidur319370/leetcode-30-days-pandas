import pandas as pd


def find_patients(patients: pd.DataFrame) -> pd.DataFrame:
    c1 = patients['conditions'].str.startswith('DIAB1')
    c2 = patients['conditions'].str.contains(r' DIAB1', regex=True)
    res = patients[c1 | c2]
    return res


# Time:O(n*m)
# Space: O(n+k)

data = [[1, 'Daniel', 'YFEV COUGH'], [2, 'Alice', ''], [3, 'Bob', 'DIAB100 MYOP'], [4, 'George', 'ACNE DIAB100'],
        [5, 'Alain', 'DIAB201']]
patients = pd.DataFrame(data, columns=['patient_id', 'patient_name', 'conditions']).astype(
    {'patient_id': 'int64', 'patient_name': 'object', 'conditions': 'object'})

print(find_patients(patients))
