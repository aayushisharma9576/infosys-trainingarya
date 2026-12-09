#define a pattern to mtch a lowercase letter followed by one or more digit

import re

pattern = r"^[a-z][0-9]+$"

string = "a123"

if re.match(pattern, string):
    print("Pattern matched")
else:
    print("Pattern not matched")
