#match ;foo' only if it is follwed by bar
import re

pattern = r"foo(?=bar)"
text = "foobar"
match = re.search(pattern, text)
print("Match found" if match else "No match found")