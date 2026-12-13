def searchStrings(s1, s2, start_index=0, index2=0, remaining=None, found=False, max2=None):
    if max2 is None:
        if len(s1) == 0:
            return True
        if len(s2) == 0 or len(s1) > len(s2):
            return False
        max2 = len(s2) - 1
        remaining = list(s1)

    if start_index + len(s1) > len(s2):
        return False

    if s2[index2] in remaining:
        next_remaining = remaining.copy()
        next_remaining.remove(s2[index2])

        if len(next_remaining) == 0:
            return True

        if index2 < max2:
            found = searchStrings(
                s1=s1,
                s2=s2,
                start_index=start_index,
                index2=index2 + 1,
                remaining=next_remaining,
                found=found,
                max2=max2,
            )
            if found:
                return True
            
    if start_index + 1 <= len(s2) - len(s1):
        return searchStrings(
            s1=s1,
            s2=s2,
            start_index=start_index + 1,
            index2=start_index + 1,
            remaining=list(s1),
            found=found,
            max2=max2,
        )
    return found

# TEST CASES
print(" \nTEST 1 - VALID SUBSTRING: \'ba\' in \'eidbaooo\'")
print(f"{searchStrings('ba', 'eidbaaoo')}")

print(" \nTEST 2 - INVALID SUBSTRING: \'ba\' in \'eidboaoo\'")
print(f"{searchStrings('ba', 'eidboaoo')}")

print("\nTEST 3: EMPTY SUBSTRING")
print(f"{searchStrings('', 'eidboaoo')}")

print("\nTEST 4: EMPTY STRING")
print(f"{searchStrings('ba', "")}")

print("\nTEST 5: EMPTY SUBSTRING AND EMPTY STRING")
print(f"{searchStrings('', "")}")

print("\nTEST 6: SPECIAL CHARACTERS AND NUMBERS")
print(f"{searchStrings('$10', '_______0$1______')}")