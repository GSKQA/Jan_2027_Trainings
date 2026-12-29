"""
a = 10 # integer
b = 20.1 # float
c = a+b
print(c) # float
print(type(c)) # float  # implicit conversation
# explicit
marks = "90" ### string
print("before converting->", type(marks)) # str
actual_marks = int(marks)
print("after converting",type(actual_marks)) # int
print("boolean")
is_checked = "True"
print("before converting->", type(is_checked)) # str
actual_checked = bool(is_checked)
print("after converting",type(actual_checked)) # bool
print("after converting",type(float(a))) # bool
print("after converting",type(str(a))) # bool
res = "2-3"
print(eval(res))

# to get ascii value
letter = "y"
asci_value = ord(letter)
print(chr(asci_value))
print("list tuple ")
l = [12,34,90]  #
print(type(l))
t = tuple(l)
l1 = list(t)
print(type(l1))
s = set(l1)
print(type(s))
##dict(l)

"""
from pickletools import read_string1

"""


## conditional statements

color = " mp"  # 200
if color == "green": # indentation
    print("Go")
elif color == "red":
    print("stop")
elif color == "yellow":
    print("Ready/Slow")
elif color == "yellow":
    print("Ready/Slow")
elif color == "yellow":
    print("Ready/Slow")
elif color == "ka":
    print("ka")
elif color == "mp":
    print("mp")  # 2 seconds
else:
    print("color is invalid")
    
    
## switch case
color = " mp"  # 200

match color:

    case "red":
        print("stop")
    case "green":
        print("go")
    case "yellow":
        print("wait/ready")
    case "yellow":
        print("wait/ready")
    case "mp":
        print("mp")
    case "slow":
        print("wait/ready")
    case default:
        print("invalid color")

"""
### looping statements

# 1 - st po
# 10 - end position
# end position -1 : 9

"""

for cur in range(1,10,2):
    print(cur)
    
for cur in range(10,0,-2):
    print(cur)

for cur in range(1,10):
    print(cur)
    if cur==5:
        continue # break 
        
"""

l = ["Nagaraju", "Uft", "Python"]
"""
e = enumerate(l)
print(next(e)) ##(0, 'Nagaraju') : tuple 
print(next(e)) ##(1, 'uft') : tuple 
print(next(e))

for index,value in enumerate(l,start=3):
    print(index,value)


n = 10
i = 0

while i<=n:
    print(i)
    i = i+1 # 1
    print(i)
    if i == 3:
        break


"""

l = ["Nagaraju", "Uft", "Python"]
itr_d = iter(l)
print(next(itr_d))
print(next(itr_d))
print(next(itr_d))

a = 10
if a > 5:
    print("Python")
else:
    print("Java")

#### 10,8,6,4,2
