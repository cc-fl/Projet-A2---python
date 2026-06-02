from physics import *

v1 = Speed_vector(100, 0)
v2 = Speed_vector(0, 72)
v3 = Speed_vector(30, 40)

v1.limit_speed(50)
v2.limit_speed(50)
v3.limit_speed(50)
print(v1)
print(v2)
print(v3)

print(v1, v2)

