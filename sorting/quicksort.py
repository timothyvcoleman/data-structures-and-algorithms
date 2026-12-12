# worse case complexity: O(n^2)
# average case complextity: O(log n) - distinct elements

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


def sortString(array, p, r):  # O(k log k) average, O(k^2) worst
    if p < r:
        # partition: lines 31 - 40
        x = array[r]
        i = p - 1

        for j in range(p, r):
            if array[j] <= x:
                i += 1
                array[i], array[j] = array[j], array[i]

        array[i + 1], array[r] = array[r], array[i + 1]
        q = i + 1

        sortString(array, p, q - 1)
        sortString(array, q + 1, r)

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

print(f"\nTEST 8: REVERSED WORDS: [\'abcde\', \'edcba\', \'aaaaa\']")
print(processWords(["abcde", "edcba", "aaaaa"])) # worst case scenario
