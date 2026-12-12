# Given an array of strings Strings, group the words that are anagrams to each other. You can return the answer in any order

words = ["bucket","rat","mango","tango","ogtan","tar"]

def processWords(array): # O(n^2 log n)
    sorted_words = {}

    # run merge sort for each word 
    for word in array: # O(n)
        chars = list(word) # O(1)
        sortString(chars, 0, len(chars) - 1) # O(log n)

        anagram = "".join(chars)

        # if anagram exists as key with sorted_word dict
        if anagram in sorted_words:
            sorted_words[anagram].append(word) # O(1)
        else:
            sorted_words[anagram] = [word] # O(1)

    # return all the values
    return list(sorted_words.values())


def sortString(array, p, r): # O(n log n)
    # stop recursion when 1 or 0 elements remain
    if p >= r: # O(1)
        return array
    
    q = (p + r) // 2 # O(1)
    sortString(array, p, q)
    sortString(array, q + 1, r)

    # Merge: lines 35 to 67
    nL = q - p + 1 # length of A[p : q]
    nR = r - q # length of A[q + 1 : r]

    # intialize subarrays
    L = array[0:nL]
    R = array[0:nR]

    # assign values to subarray
    for i in range(nL):
        L[i] = array[p + i] # O(n)
    for j in range(nR):
        R[j] = array[q + j + 1] #O(n)

    i = 0; j = 0; k = p; # O(3)

    while i < nL and j < nR:   # if neither subarray has been processed entirely // O(n)
        if L[i] <= R[j]:
            array[k] = L[i]
            i += 1 # O(2)
        else:
            array[k] = R[j]
            j += 1 
        k += 1

    while i < nL: # if the latter subarray has been processed entirely // O(n)
        array[k] = L[i]
        i += 1
        k += 1

    while j < nR:   # if the former subarray has been processed entirely // O(n)
        array[k] = R[j] # O
        j += 1
        k += 1

print("\nTEST CASES")
print(f"\nTEST 1: STANDARD WORDS: {words}")
print(processWords(words))

print("\nTEST 2: EMPTY ARRAY")
print(processWords([]))

print(f"\nTEST 3: ALL WORDS SHARE ANAGRAM ROOT: [\'listen\', \'silent\', \'enlist\', \'tinsel\']")
print(processWords(["listen", "silent", "enlist", "tinsel"]))

print(f"\nTEST 4: NO WORDS SHARE ANAGRAM ROOT: [\'apple\', \'banana\', \'cherry\']")
print(processWords(["apple", "banana", "cherry"]))

print(f"\nTEST 5: ALL WORDS SHARE ANAGRAM ROOT: [\'\', \'\', \'a\', \'b\', \'a\']")
print(processWords(["", "", "a", "b", "a"]))

print(f"\nTEST 6: ALL WORDS SHARE ANAGRAM ROOT: [\'aab\', \'aba\', \'baa\', \'abb\', \'bab\']")
print(processWords(["aab", "aba", "baa", "abb", "bab"]))

print(f"\nTEST 7: CASE SENSITIVITY: [\'Tea\', \'eat\', \'ate\', \'Eat\']")
print(processWords(["Tea", "eat", "ate", "Eat"]))