# for i in range(3):
#     for j in range(4):
#         print(i,j)
#
# # square pattern
# for a in range(4):
#     for b in range(4):
#         print("*",end= " ")
#     print()
#
# # tringle pattern
# for c in range(10,30):
#     for d in range(c):
#         print("*",end= "")
#     print()
# # table using nested loop
#
# for e in range(10,15):
#     for f in range(1,11):
#         print(e*f,end=" ")
#     print()
# pyramid

# n = 4
# for h in range(1,n+1):
#
#     for m in range(n-h):
#       print("*",end=" ")
#     for o in range(2*h - 1):
#       print("*",end=" ")
#
#     print()
n = 4

for h in range(1, n + 1):

    for m in range(n - h):
        print(" ", end=" ")  # spaces

    for o in range(2 * h - 1):
        print("*", end=" ")

    print()