# Tuple Operation 

# Concatenating Tuples
coordinates = (37.9296, -96.8256)
meta_data = ('Latitude','Longitudes')
full_data = coordinates + meta_data

print(full_data)

#Repeating Tuples
repeating_tuple = (1,2) * 3
print(repeating_tuple)

# Tuple Slicing
tuple_data = (1,2,3,4,5)
sliced_tuple = tuple_data[1:3]
print(sliced_tuple)

#Reverse
reversed_data = tuple_data[::-1]
print(reversed_data)

#Counting Elements (count())
my_tuple = (1,1,2,2,2,3,3)
print(my_tuple.count(2))


#Iteration
for label in meta_data:
    print(f'Data table: {label}')

# Sorting
t1 = (5,2,5,36,1,2,8)
print(sorted(t1))