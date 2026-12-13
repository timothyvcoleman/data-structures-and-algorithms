# Given two strings s1 and s2, return true if s2 contains a permutation of s1, or false otherwise. In other words,
# return true if one of s1's permutations is the substring of s2.

s1 = "ab"
s2 = "eidbaooo"

def searchStrings(s1, s2, i=None, found=False, max=None, direction=None):
    if i is None:
        max = len(s1) - 1
        i = 0
        if len(s1) == 0 or len(s2) == 0:
            return found
    
    if len(s1) > 1:
        found = searchStrings(s1[i], s2, i, found, max, direction)
        if found:
            if i == max:
                found = True
            else:
                i += 1
                return searchStrings(s1, s2, i, found, max, direction)
        else:
            return found

    elif len(s2) > 1:
        for j in range(len(s2) - 1):
            found = searchStrings(s1, s2[j], i, found, max, direction)
            if found and max == j:
                return True

    elif len(s1) == len(s2) and s1[0] == s2[0]:
        found = True
        return found

    return found

print(searchStrings("oov", "eidbaooo"))
