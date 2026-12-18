
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

print("Set A:", A)
print("Set B:", B)

# Add 70 to Set A
A.add(70)
print("After adding 70:", A)

# Add 80 and 90 using update()
A.update([80, 90])
print("After update:", A)

# Display number of elements
print("Number of elements:", len(A))

# Remove 20
A.remove(20)
print("After removing 20:", A)

# Remove 100 using discard()
A.discard(100)
print("After discard:", A)

# Create backup copy
backup = A.copy()
print("Backup of A:", backup)

# Remove any one element
A.pop()
print("After pop:", A)

# Set operations
print("Union:", A.union(B))
print("Intersection:", A.intersection(B))
print("Difference:", A.difference(B))
print("Symmetric Difference:", A.symmetric_difference(B))

# Subset and Superset
print("Subset:", A.issubset(B))
print("Superset:", A.issuperset(B))

# Disjoint
print("Disjoint:", A.isdisjoint(B))

# Clear Set A
A.clear()
print("After clearing A:", A)
print("Length of A:", len(A))
print("Backup:", backup)
