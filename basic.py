import re

text = "price is $100 and  $5000"
pattern = r"\$(\d+)"
matches = re.findall(pattern, text)
print(matches)  # Output: ['100', '5000']