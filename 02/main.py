INPUTFILE = 'input.txt'

file = open(INPUTFILE, 'r')
raw_content = file.readlines()

order = ['r', 'o', 'y', 'g', 'b', 'v']

'''
sum = 0
current = 'r'
for item in raw_content:
    for char in item:
        if order.index(char) == order.index(current):
            sum += 6
        elif order.index(char) - order.index(current) > 0:
            sum += order.index(char) - order.index(current)
        else:
            sum += order.index(char) - order.index(current) + 6
        current = char

print(sum)
'''

rearrange_dict = {}
for item in raw_content:
    for char in item:
        if char in rearrange_dict.keys():
            rearrange_dict[char] += 1
        else:
            rearrange_dict[char] = 1

rearranged = ''

if 'r' in rearrange_dict:
    for i in range(rearrange_dict['r']):
        rearranged += 'r'
if 'v' in rearrange_dict:
    for i in range(rearrange_dict['v']):
        rearranged += 'v'
if 'b' in rearrange_dict:    
    for i in range(rearrange_dict['b']):
        rearranged += 'b'
if 'g' in rearrange_dict:
    for i in range(rearrange_dict['g']):
        rearranged += 'g'
if 'y' in rearrange_dict:
    for i in range(rearrange_dict['y']):
        rearranged += 'y'
if 'o' in rearrange_dict:
    for i in range(rearrange_dict['o']):
        rearranged += 'o'


sum = 0
current = 'r'
for char in rearranged:
    if order.index(char) == order.index(current):
        sum += 6
    elif order.index(char) - order.index(current) > 0:
        sum += order.index(char) - order.index(current)
    else:
        sum += order.index(char) - order.index(current) + 6
    current = char

print(sum)