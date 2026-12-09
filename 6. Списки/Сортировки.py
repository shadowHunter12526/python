lst = ['a', 'abba', 'c', 'bb', 's', 'aba', 'bbb']
lst.sort(key=lambda x:(len(x), [-ord(c) for c in x]))
print(lst) # ['a', 'c', 's', 'bb', 'aba', 'bbb', 'abba']



lst = [1, 4001, 3, 22, 7, 312, 222]
lst.sort(key=lambda x:(len(str(x)), -x))
print(lst)



def compare(x):
    return len(str(x)), -x

lst = [1, 4001, 3, 22, 7, 312, 222]
lst.sort(key=compare)
print(lst)