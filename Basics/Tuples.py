# Basics
# Used when we dont want to lose on data , so Tuples are Immutables

# Tuples Declaration 
location = (37.9296, -96.8584)

empty_tuple = tuple()
empty_tuple2 = ()

single = (10, ) # single value tuple
not_a_tuple=(12) # this is not a tuple, but a integer

# another way to create tuple
nums = tuple[(10,12,13)]
letters = tuple('hello')

# print(location[0])

# Tuple unpacking
coordinates = (37.9296, -96.8584)
latitude, longitude = coordinates #distributes values orderly
# print(latitude, longitude)

# Nested Tuples
matrix = (
    (1,2,3),
    (4,5,6),
    (7,8,9)
)

print(matrix[0][2])

if (1,2,3) in matrix:
    print("found!")
