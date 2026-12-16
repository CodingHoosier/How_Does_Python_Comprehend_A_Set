# https://www.youtube.com/watch?v=uG_7C7cwOCg
# How Does Python Comprehend A Set?
# We don't need any libraries!
# Here's a set to work with:
my_set = {"A", "B", "C", "D"}
print(f"my_set is of type {type(my_set)}")
# Let's apply list comprehension to the set.
data = [k for k in my_set]
print(f"data is of type {type(data)}")
print(f"data is {data}")
# We can make a set from the list if we want:
new = set(data)
print(f"new is of type {type(new)}")
print(f"new is {new}")  
# The previous example didn't do much 
#  because we just 
#  copied the set to a list.
# Let's make the data more 
#  interesting by applying 
#  a transformation.
# We'll capitalize each 
#  string in the set.
# AND we'll make the new data 
#  a set instead of a list.
my_set = {"Z", "Y", "X", "W"}
data = set([k.upper() for k in my_set])
print(f"data is {data}")
# So, we've seen that 
#  list comprehension 
#  can be applied to a set.
# The result is a set, 
#  and we could also convert it
#  to a list if we wanted to.
# Here's a more interesting example.
# It's tricky, so be careful.
# Note that two of the strings 
#  in the set end with 
#  the same character.
my_set = {"Az", "By", "Cx", "Wx"}
data = set([k[-1] for k in my_set])  
print(f"original data is {my_set}")
print(f"transformed data is {data}")
# Note that the result is a set 
#  of the last characters 
#  of each string in the original set.
# BUT the duplicate is gone.
# Because sets don't allow duplicates,
#  the result is a set of unique last characters.
