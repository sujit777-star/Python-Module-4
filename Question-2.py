dict1 = {'a': 10, 'b': 20}
dict2 = {'b': 30, 'c': 40}


def merge():
    return {**dict1, **dict2}


print("dict1:", dict1)
print("dict2:", dict2)
print("Merged dictionary:", merge())
