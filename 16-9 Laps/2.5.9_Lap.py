raw_txt = input("Enter the text: ")
all_nums =""
for char in raw_txt:
    if char.isdigit():
        all_nums += char

sum=0
for i in all_nums:
    sum += int(i)

while sum >= 10:
    new_sum=0
    for i in str(sum):
        new_sum += int(i)
    sum=new_sum
else:
    print(sum)