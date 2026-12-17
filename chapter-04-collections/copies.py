from copy import deepcopy
rows = [[3]]
shallow = rows.copy()
deep = deepcopy(rows)
rows[0][0] = 8
print(rows, shallow, deep)
print(rows[0] is shallow[0])
