#check if the sstring start with hello

import re

string = "hello, how are you?"

if re.match(r"^hello", string):
    print("String starts with hello")
else:
    print("String does not start with hello")
