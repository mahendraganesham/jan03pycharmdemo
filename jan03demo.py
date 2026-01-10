# a=10
# b=20
# c=a+b
# print(c)

# a=[40,26,54,3,34]
# for i in a:
#  print(i)

# my_tuple = (1, 2, 50.6)
# for i in my_tuple:
#  print(i)
#
#  print(my_tuple[2])

# my_set={10,49,73,742,50.6,"bsh"}
# print(type(my_set))
# my_set.add("tent")
# print(my_set)
# for i in my_set:
#  print(i)

# a=[40,26,54,3,34,80.67,"java"]
# print(a[6])

my_dict = {'a':1, 'b':2, 8:3}
print(my_dict['b'])
my_dict['d'] = 4
for i in list(my_dict.keys()): print(i)

for k, v in my_dict.items():
 print(v)
 print(k)
print(my_dict.items())
print(my_dict.keys())
print(my_dict.get('x',"notfound"))