import set_module
A=map(int,input("Enter set A elements: ").split())
A=set(A)
B=map(int,input("Enter set B elements: ").split())
B=set(B)
print("Union:",set_module.s_union(A,B))
print("Intersection:",set_module.s_intersection(A,B))
print("Difference:",set_module.s_difference(A,B))
print("Symmetric difference:",set_module.s_symmetric_difference(A,B))
