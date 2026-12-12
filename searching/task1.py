ints1 = [4,9,10,13,17,19,21] # target = 17
ints2 = [2,4,6,8,10,14,16] # target = 12
ints3 = [] # target =  0

def searchArray(target, array, start=0, end=None, direction=None):
    if len(array) > 0:
        if end is None:
            end = len(array) - 1

        mid = (start + end) // 2

        if array[mid] != target:
            if start < end:
                if array[mid] > target:
                    yield from searchArray(
                        target=target,
                        array=array,
                        start=start,
                        end=mid - 1,
                        direction=direction
                        )
                if array[mid] < target:
                    yield from searchArray(
                        target=target,
                        array=array,
                        start=mid + 1,
                        end=end,
                        direction=direction
                        )
        else:
            if start < end:
                # this branch only recursively traverses left
                if array[mid] >= target and direction != "right":
                    yield from searchArray(
                        target=target,
                        array=array,
                        start=start,
                        end=mid - 1,
                        direction="left"
                        )
            yield mid
            if start < end:
                # this branch only recursively traverses right
                if array[mid] <= target and direction != "left":
                    yield from searchArray(
                        target=target,
                        array=array,
                        start=mid + 1,
                        end=end,
                        direction="right"
                        )  

def processSearch(target, array=[]):
    indices = list(searchArray(target, array))

    if len(indices) == 0:
        return [-1, -1]
    elif len(indices) == 1:
        return [indices[0], indices[0]]
    else:
        return [indices[0], indices[-1]]

print(processSearch(17, ints1))
print(processSearch(12, ints2))
print(processSearch(0, ints3))

print("\nTEST CASES")
print("\nCASE 1: FRONT OF LIST")
print("Target: 0, List: [0, 0, 2, 3, 4, 5, 6, 7]" )
print(f"Output: {processSearch(0, [0, 0, 2, 3, 4, 5, 6, 7])}")

print("\nCASE 2: BACK OF LIST")
print("Target: 7, List: [0, 1, 2, 3, 4, 5, 7, 7]" )
print(f"Output: {processSearch(7, [0, 1, 2, 3, 4, 5, 7, 7])}")

print("\nCASE 3: REPEAT VALUES ")
print("Target: 4, List: [0, 1, 2, 3, 4, 4, 4, 7]" )
print(f"Output: {processSearch(4, [4, 4, 4, 4, 4, 4, 4, 4])}")
