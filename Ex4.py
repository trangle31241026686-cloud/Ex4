# 1.Write python program
# a)Convert two lists into a dictionary
list1 = ['a', 'b', 'c']
list2 = [1, 2, 3]
dict_from_lists = dict(zip(list1, list2))
print("a) Dictionary from two lists:", dict_from_lists)

# b)Merge two Python dictionaries into one
dict1 = {'a': 1, 'b': 2}
dict2 = {'c': 3, 'd': 4}
merged_dict = {**dict1, **dict2}
print("b) Merged dictionary:", dict1)

# c)Print the value of key ‘history’ from the below dict
d = {'id': 4, 'history':'sample', 'price':73}
print("c) Value of 'history':", d['history'])

# a)Initialize dictionary with default values
keys = ['a', 'b', 'c']
default_value = 0
initialized_dict = dict.fromkeys(keys, default_value)
print("a) Dictionary with default values: ", initialized_dict)

# b)Create a dictionary by extracting the keys from a given dictionary
d0 = {'a': 1, 'b': 2, 'c': 3}
d_new = dict.fromkeys(d0.keys())
print("b) Dictionary by extracting the keys: ", d_new)

# c)Delete a list of keys from a dictionary
keys_to_delete = ['a', 'c']
original_dict = {'a': 1, 'b': 2, 'c': 3}
for key in keys_to_delete:
    original_dict.pop(key, None)
print("c) Dictionary after deleting keys:", original_dict)

# d)Check if a value exists in a dictionary
d = {'a': 4, 'b': 18, 'c': 73 }
value = 18
exists = value in d.values()
print("d) Does the value 18 exist in dict1?", exists)

# e)Rename key of a dictionary
dict_rename = {'a': 1, 'b': 2, 'c': 3}
dict_rename['new_key'] = dict_rename.pop('b')
print("e) Dictionary after renaming key 'b' to 'new_b':", dict_rename)

# f)Get the key of a minimum value from the following dictionary
sample_dict = {'a': 4, 'b': 18, 'c': 73}
min_key = min(sample_dict, key=sample_dict.get)
print("f) Key with minimum value:", min_key)

# a)Change value of a key in a nested dictionary
nested_dict = {'outer': {'inner': {'key': 'old_value'}}}
nested_dict['outer']['inner']['key'] = 'new_value'
print("a) Nested dictionary after value change:", nested_dict)

# 2.Write a Python program that counts the number of times characters appear in a text paragraph and its appearing positions.
s = ("Keys views are set-like since their entries are unique and hashable. "
     "Items views also have set-like "
     "operations since the (key, value) pairs are unique and the keys are hashable. ")

stats = {}
for ch in s:
    if stats.get(ch) is None:
        stats[ch] = 1
    else:
        dem = int(stats[ch]) + 1
        stats[ch] = dem

for key in stats.keys():
    print(f"Ky tu {key} xuat hien {stats[key]} lan")

# 3.Write a program using a dictionary containing keys starting from 1 and valuescontaining prime numbers less than a value N.
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

N = 20
primes_dict = {i+1: num for i, num in enumerate([n for n in range(2, N) if is_prime(n)])}
print("Dictionary with prime numbers less than", N, ":", primes_dict)