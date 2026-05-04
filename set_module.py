def s_union(s1,s2):
    return s1|s2
def s_intersection(s1,s2):
    return s1&s2
def s_difference(s1,s2):
    ch=input("(s1-s2/s2-s1):")
    if ch=='s1-s2':
        return s1-s2
    else:
        return s2-s1
def s_symmetric_difference(s1,s2):
    return s1^s2