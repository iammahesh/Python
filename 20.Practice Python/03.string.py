# String
value = "  welcome to python  "

print(value)
print(value.strip()) # Remove surrounding whitespace
print(value.upper())
print(value.lower())
print(value.strip().capitalize())
print(value.strip().title())
print(value.strip().replace('python','java'))
print(value.strip().find("t"))

# string[start:stop:step]
language = "PythonProgramming"
print(language[0:6]) # Python
print(language[:6]) # Python
print(language[6:]) # Programming
# Copy the complete string
print(language[:]) 
# Using step 
print(language[::2]) # PtoPormig
print(language[::-1]) # gnimmargorPnohtyP

# String length – len()
print(len(language)) # 17
# Center text
print("Python".center(12, "-")) # ---Python---

# Pad with zeros
print("42".zfill(5)) # 00042

# Remove a prefix
print("Python Programming".removeprefix("Python ")) # Programming

# Remove a suffix
print("report.pdf".removesuffix(".pdf")) # report

# Split lines
text = "Python\nJavaScript\nTypeScript"
print(text.splitlines()) # ['Python', 'JavaScript', 'TypeScript']




