import os 

# cwd = os.getcwd()
# print(cwd)

# cdr = os.chdir('C:\\Windows')

# dlist = os.listdir("D:")
# print(dlist)

# os.rmdir("D:\\Python\\try")


# os.remove('D:/Python/class 13/zip_unzip.py')

# os.rename('D:/Python/Class 14/filehandling.py', 'file_handling.py')

exists = os.path.exists("D:/Python/Class 14/file_handling.py")

print(exists)

checkfile = os.path.isfile('D:/Python/Class 14/file_handling.py')

print(checkfile)

checkdir = os.path.isdir("D:/Python/Class 14")

print(checkdir)

join = os.path.join('D:/Python/Class 14/file_handling.py', 'D:\\Python\\class 13\\abc\\abc\\aaa\\test.py')
print(join)