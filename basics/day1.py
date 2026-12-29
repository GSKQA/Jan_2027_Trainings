source_code = """
a=10
b=20
c=a+b
print(c)

import dis
res = dis.dis(source_code)
print(res)
"""

a=10
b=a
c=a+b
print(c)
print(id(a))
print(id(b))

## 140711060686232 # 140711060686232
#String username = "Test"
#String password = "Test"

Name = "Test"
print("Name -> ",type(Name))
NAME = "Auto"
nAME = "TET"
num = 12
print("num -> ",type(num))
f = 10.9
d = {"KA":"BLR","MH":"MUN"}
print("num -> ",type(d))
l = [12,676,90]
t = (12,45,89)
s1 = "Test"
s2 = 'Test'
s3 = """"
Test Automation
"""

###############################################
# input and output functions

## input -> input
## output -> print
"""
a = input("enter the value\n")
print(a)
"""
"""

username = "Test"
password = "Password"
print(username,password,sep="-")

"""
print("Hello",end= "")
print("Automation")
print(10/3)


l = ["Naga","Auto"]

res = enumerate(l)
print(next(res))
print(next(res))











