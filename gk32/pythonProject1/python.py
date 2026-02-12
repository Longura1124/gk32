#1
# numbers = [1,2,3,4,5]
# #
# # try:
# #     a = int(input("enter a number jigar:"))
# #     print(numbers[a])
# # except IndexError:
# #     print("aee jigaar dzaan xom ar xochesh?")


# 2
# try:
#     with open("titanic,txt", "r") as f:
#         content = f.read()
#         print(content)
# except FileNotFoundError:
#     print("nietu file jigar")
# except:
#     print("nebismieri sxva yleoba")

# 3
try:
    a = 3
    b = 2
    c = 12
    if a + b > c and a + c > b and b + c > a:
        average = (a+b+c) / 3
        print(average)
    else:
        raise ValueError("tringle not tringeling uk")
except Exception as n:
    print(n)