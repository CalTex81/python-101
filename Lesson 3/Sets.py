# We can declare a set with a few numbers like so.

set1 = {1, 2, 3, 4, 5}
set2 = {2, 6, 7, 8, 9, 10}

# We can add a new number to the set.

set1.add(6)

print(set1)

set1.remove(1)

print(set1)

# We can use the union() method to combine two sets that will contain all the unique elements from both sets.
# Any repeating elements will only be included once in the union set (duplicates are removed).

union_set = set1.union(set2)

print(union_set)

# We can also use the intersection() method to find the common elements between two sets.

intersect_set = set1.intersection(set2)

print(intersect_set)

# Another method called the difference() method will return the elements that are in the first set but not in the second set.

difference_set = set1.difference(set2)

print(difference_set)

# We can also check if a value is there in a set using the 'in' keyword.

print ({3 in set1})
print ({3 in set2})

# A boolean is given as output indicating whether the value is in the set or not.