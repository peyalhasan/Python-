import shutil

# shutil.copy('sis.py', 'basis.py')

# disk = shutil.disk_usage('C:')
# print(disk)

# print(f'Total space: {disk.total // (1024 ** 3)} GB')
# print(f'Free space: {disk.free // (1024 ** 3)} GB')

shutil.copytree("ABC", "XYZ")              # copy a whole directory
print("Directory copied")