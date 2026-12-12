ints = [[1,3,5,7],[10,11,16,20],[23,30,34,60]] # target = 3

def searchArray(target, array, start=0, end=None, found=False, array_start=0, array_end=None):
    if len(array) > 0:
        if isinstance(array[0], int) and found is False:
            if end is None:
                end = len(array) - 1

            mid = (start + end) // 2

            if array[mid] == target:
                found = True
                return found
            
            if start < end:
                if array[mid] <= target:
                    return searchArray(
                        target=target,
                        array=array,
                        start=mid + 1,
                        end=end,
                        found=found,
                        array_start=array_start,
                        array_end=array_end
                        )
                elif array[mid] >= target:
                    return searchArray(
                        target=target,
                        array=array,
                        start=start,
                        end=mid - 1,
                        found=found,
                        array_start=array_start,
                        array_end=array_end
                        )
                
        elif isinstance(array[0], list) and found is False:
            if array_end is None:
                if array[0][0] > target or array[-1][-1] < target:
                    return False
                array_end = len(array) - 1

            mid_array = (array_end + array_start) // 2

            if array[mid_array - 1][-1] < target and array[mid_array][0] > target:
                return False
            elif array[mid_array][-1] >= target and array[mid_array][0] <= target:
                return searchArray(
                    target=target,
                    array=array[mid_array],
                    start=start,
                    end=end,
                    found=found,
                    array_start=array_start,
                    array_end=array_end
                    )
            elif array[mid_array][0] > target:
                return searchArray(
                    target=target,
                    array=array,
                    start=start,
                    end=end,
                    found=found,
                    array_start=array_start,
                    array_end=mid_array - 1,
                    )
            elif array[mid_array][-1] < target:
                return searchArray(
                    target=target,
                    array=array,
                    start=start,
                    end=end,
                    found=found,
                    array_start=(mid_array + 1),
                    array_end=array_end
                )
    return found


def testAllElements(ints):
    print(f"\nTESTING EACH INTEGER: {ints}\n")
    for array in ints:
        for num in array:
            print(f"{num}: {searchArray(num, ints)}")

print("\nTESTING INVALID INTEGERS")
print(f"\n4: {searchArray(4, ints)}") # invalid number inside of nested array
print(f"\n8:  {searchArray(8, ints)}") # invalid number inbetween nested array
print(f"\n0:  {searchArray(0, ints)}") # invalid number below entire array
print(f"\n100:  {searchArray(100, ints)}") # invalid number after entire array

testAllElements(ints)