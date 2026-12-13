import zipfile

# with zipfile.ZipFile('test.zip', 'w') as zip_file:
#     zip_file.write('previous class')


with zipfile.ZipFile('test.zip', 'r') as zip_file:
    zip_file.extract('Visual')