# 1 Temperature Converter
temp = input("Enter your temperature: ")

def cToFConverter(c):
     return c * 9 / 5 + 32     
try:
    c = float(temp)

    fahren = cToFConverter(c)

    print(f"{c} C = {fahren} F")
except:
        print("Please input a valid number!")


#2 List Statistics 

marks = input("Enter all marks seperate by space: ")
marks = marks.split()
marks = [int(x) for x in marks]

height = marks[0]
lowest = marks[0]
sum = 0
competent = []

for i in marks:
    if(i > height):
        height = i
    
    if(i < lowest):
        lowest = i

    sum += i

    if(i>=70):
         competent.append(i)

avarage = sum / len(marks)

print("Highest: ", height)
print("Lowest: ", lowest)
print("Avarage: ", avarage)
print("Marks 70 or above: ", competent)

# 3 Word Frequency Conter 

sentence = input("Enter a sentence: ").lower().split()

wordCount = {}

for i in sentence:
    if i in wordCount:
        wordCount[i] += 1
    else:
        wordCount[i] = 1
print(wordCount)

# 4 Multiplication Table 

num = input("Enter your number: ")

try:
    num = int(num)

    start = 1
    while start <= 10:
         print(f"{num} x {start} = {num * start}")
         start +=1
except:
        print("Please input a valid number!")


# #5 Course Enrollment 

python_class = {"Rahim", "Karim", "Sadia", "Nusrat", "Tanvir"}
web_class = {"Karim", "Nusrat", "Arif", "Mitu"}

a = python_class.intersection(web_class)
b = python_class.difference(web_class)
c = python_class.union(web_class)
print(f"Both Classes: {a}")
print(f"Only Python: {b}")
print(f"Total unique students: {len(c)} ")
