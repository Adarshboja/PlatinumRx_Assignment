# 02_Remove_Duplicates.py
s = input("Enter string: ")
result = ""

for ch in s:
    if ch not in result:
        result += ch

print("Unique string:", result)