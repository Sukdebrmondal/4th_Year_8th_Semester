# # list -> add and delete
# shoping=["bread","coffe","sugar"]
# print(shoping)

# for i in range(3):
#     print(i)


# for item in shoping:
#     print(item)

# # append
# shoping.append("curd")
# print(shoping)


# shoping=["bread","coffe","sugar"]
# print(shoping[0])

# for i in range(3):
#     print(shoping[i])

# insert specific position
# shoping.insert(1,"oil")
# print(shoping)


# for i in shoping:
#     print(i)

# age = [12,34,25,13,12,12,57,43,2,1,76,32,65,97]
# age.count(25)
# print(age.count(12))
# print(len(age))


# oprations
# age = [12,34,25,13,12,12,57,43,2,1,76,32,65,97]
# age.sort()
# print(age)

# age.reverse()
# print(age)


# slicing
# student = ["amit","rajkumar","asish","anu","sukdeb"]
# student.sort()
# print(student)

# student.insert(3,"sukdeb")
# print(student)

# slicing -> ;list_name[start_index:end_index+1] default start =0
# default end index - len(list)
# print(student[:])
# print(student[1:])
# print(student[:4])
# print(student[1:5])


# Crowd Computing
# from statistics import mean


# estimate = [1000,230,450,143,96,654,345,523,132,145,374,243,264,123,187,125,321,2423,254,567]
# estimate.sort()
# print(len(estimate))
# print("print sorted value\n")
# for i in range(len(estimate)):
#     print(estimate[i])


# tv=int(0.1 * len(estimate))
# estimate = estimate[tv:]
# print("print estimate first value\n")
# for i in range(len(estimate)):
#     print(estimate[i])

# estimate = estimate[:len(estimate)-tv]
# print("\nprint estimate last value")
# for i in range(len(estimate)):
#     print(estimate[i])

# print("\nmean")
# print(mean(estimate))



# import importlib

# try:
#     plt = importlib.import_module("matplotlib.pyplot")
#     plt.plot([1, 2, 3, 4], [5, 6, 7, 8])
#     plt.show()
# except ModuleNotFoundError:
#     print("Matplotlib is not installed. Install it with: pip install matplotlib")


import matplotlib.pyplot as plt
plt.plot([1,2,3,4],[5,6,7,8])