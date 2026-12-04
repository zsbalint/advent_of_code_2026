INPUTFILE = 'input.txt'

file = open(INPUTFILE, 'r')
raw_content = file.readlines()
'''
ids = {}
for item in raw_content:
    item = item.replace('\n', '')
    if item in ids.keys():
        ids[item] = ids[item] + 1
    else:
        ids[item] = 1

ordered = dict(sorted(ids.items(), key=lambda item: item[1], reverse=True))
print(int(list(ordered.keys())[0]) * int(list(ordered.keys())[1]) * int(list(ordered.keys())[2]))
'''
ids = {}
for item in raw_content:
    item = item.replace('\n', '')
    if item in ids.keys():
        ids[item] = ids[item] + 1
    else:
        ids[item] = 1

ordered = dict(sorted(ids.items(), key=lambda item: item[1], reverse=False))
print(int(list(ordered.keys())[0]) * int(list(ordered.keys())[1]) * int(list(ordered.keys())[2]))