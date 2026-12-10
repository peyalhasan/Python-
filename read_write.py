
# f = open('ph.text', 'r')
# print(f.readlines())
# f.close()

with open('ph.text', 'r') as file:
    lines = file.readlines()

for line in lines:
    print(line)