#match either batman or superman
import re

pattern = r"^(batman|superman)$"
text = "batman"
match = re.match(pattern, text)
print("Match found" if match else "No match found")