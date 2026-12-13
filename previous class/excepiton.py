import re

text = 'My class starts at 1030'

match = re.search(r"\d+", text)

print(match)
if match:
    print(match.group())
else:
    print("No number found")


### Repetition

# - `*`: zero or more repetitions.
# - `+`: one or more repetitions.
# - `?`: zero or one repetition.
# - `{n}`: exactly `n` repetitions; `{m,n}`: between `m` and `n`, inclusive.''

a = 'Room 12, floor 3 color colour codes: 123 and 456'

print(re.findall(r"\d+", a))
print(re.findall(r'colou?r', a))
print(re.findall(r'\d{3}', a))

## Search, match, and full match

# - `re.search(pattern, text)` finds the first match anywhere in the text.
# - `re.match(pattern, text)` checks only at the beginning.
# - `re.fullmatch(pattern, text)` requires the entire text to match; useful for validation.
# - `re.findall(pattern, text)` returns all non-overlapping matches as a list. Capturing groups change the shape of its results.
# - `re.finditer(pattern, text)` returns match objects for non-overlapping matches.

text = "ID: 123"
num = '2324 24242 5322'

print(bool(re.search(r'\d+', text)))
print(bool(re.match(r'\d+', num)))

# fullmatch
print(bool(re.fullmatch(r'\d+', num)))
print(bool(re.fullmatch(r'\d+', '123')))