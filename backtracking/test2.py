# Given two strings s1 and s2, return true if s2 contains a permutation of s1, or false otherwise. In other words,
# return true if one of s1's permutations is the substring of s2.

s1 = "ab"
s2 = "eidbaooo"

def searchStrings(s1, s2, index1=0, index2=0, found=False, max1=None, max2=None):
    if max1 is None:
        if len(s1) == 0 or len(s2) == 0:
            return found
        max1 = len(s1) - 1
        max2 = len(s2) - 1
        
    # account for elapses second index list (if return False, go back and try a different second index)
    if s1[index1] == s2[index2]:
        if index1 < max1:
            found = searchStrings(
                s1=s1,
                s2=s2,
                index1=index1 + 1,
                index2=index1 + 1,
                found=found,
                max1=max1,
                max2=max2
                )
            
            if found:
                found = True
                return found

        elif index1 == max1:
            found = True
            return found
        
    elif index2 < max2:
        return searchStrings(
            s1=s1,
            s2=s2,
            index1=index1,
            index2=index2 + 1,
            found=found,
            max1=max1,
            max2=max2
            )
    elif s1[index1] == s1[-1] and s2[index2] == s2[-1]:
        found = False
        return found

    return found

print(searchStrings("oabod", "eidbaooo"))
