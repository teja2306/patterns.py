#1
#*****
#*****
#*****
#*****
#*****
for i in range(5):
    for j in range(5):
        print("*",end="")
    print()
#2
#*
#**
#***
#****
#*****
for i in range(5):
    for j in range(i+1):
        print("*",end="")
    print()
#3
#*****
#****
#***
#**
#*
for i in range(5):
    for j in range(5-i):
        print("*",end="")
    print()
#4
#    *
#   **
#  ***
# ****
#*****
for i in range(5):
    for j in range(4-i):
        print(" ",end="")
    for k in range(i+1):
        print("*",end="")
    print()
#5
#    *
#   * *
#  * * *
# * * * *
#* * * * *
for i in range(5):
    for j in range(4-i):
        print(" ",end="")
    for k in range(i+1):
        print("*",end=" ")
    print()
#6
#*****
#****
#***
#**
#*
for i in range(5):
    for j in range(i):
        print("",end="")
    for k in range(5-i):
        print("*",end="")
    print()
#7
#*****
# ****
#  ***
#   **
#    *
for i in range(5):
    for j in range(i):
        print(" ",end="")
    for k in range(5-i):
        print("*",end="")
    print()