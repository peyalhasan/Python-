import sys

a = 0
b = ''
c = []
d = ()
e = set()
f = {}

print(sys.version)
print(sys.platform)
print(sys.path)
print(sys.getsizeof(a))
print(sys.getsizeof(b))
print(sys.getsizeof(c))
print(sys.getsizeof(d))
print(sys.getsizeof(e))
print(sys.getsizeof(f))
print(type(f))

print(sys.executable)