s1 = input("Enter the first string: ")
s2 = input("Enter the second string: ")

yes = False
for char in s1:
    if char in s2:
        continue
    else:
        break
else :
    yes = True
    
if yes:
    print(f"the word {s1} is in the string {s2}")
else:
    print(f"the word {s1} is not in the string {s2}")