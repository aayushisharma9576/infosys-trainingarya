#email validation
import re

pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

text = "iryinbn@gmagli.vcom"
match = re.match(pattern, text)
print("Valid email" if match else "Invalid email")

text = 'nhgvbjjgvbvnn@gmail.com'
match = re.match(pattern, text)
print("Valid email" if match else "Invalid email")
    