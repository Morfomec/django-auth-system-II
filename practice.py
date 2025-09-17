# import random

# print(random.randrange(0, 29))


# a = 'Hi,there'
# print(a[1:5])

# # for x in a:
#     # print(x, end="")
#     # print('h' in a, end="")

# print('shifi'  in a)


# a = [1, 2, 3]
# aa = iter(a)

# print(next(aa))
# print(next(aa))



def check_saturday(x):
    match x:
        case 1:
            print("Tomorrow is 1st Saturday")
        case 2: 
            print("Tomorrow is 2nd Saturday")
        case 3:
            print("Tomorrow is 3rd Saturday")
        case 4:
            print("Tomorrow is 4th Saturday")
        case _:
            print("Tomorrow is not Saturday")

check_saturday(3)

