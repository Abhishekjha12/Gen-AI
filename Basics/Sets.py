# SETS BASICS
# print("I AM RUNNING SETS.PY")
# unique_ids = {1,2,3,4,'s','a'} # sets are unordered
# print(unique_ids[0])

# #if want empty set use set constructor
# empty_set = set() #empty {} creates an dictionary

# print(type({})) #dict not set


# sentences = ['Hello world', 'AI is Amazing', 'Hello world', 'Rich Guy Abhishek']
# unique_sentences = set(sentences)
# print(unique_sentences)

#FrozenSet

# immutable_tokens = frozenset(unique_ids)
# print(immutable_tokens)

# immutable_tokens.add('abc')






#SET OPERATIONS AND METHODS

unique_id = {1,2,3,1}
print(unique_id)

unique_id.add('a')
print(unique_id)


unique_id.remove('a')
print(unique_id)

immutable_element = tuple([1,2])
unique_id.add(immutable_element)
print(immutable_element)

#Iterating over a set
for uid in unique_id:
    print(uid)

#In and Not In
if 'token2' in unique_id:
    print('Token found')    
else:
    print('Token Not Found')