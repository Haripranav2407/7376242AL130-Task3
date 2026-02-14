A = [1, 2, 3, 4]
B = [3, 4, 1, 2]
if len(A) == len(B) and B in (A + A):
    print(True)
else:
    print(False)