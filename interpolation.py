def interpolation_search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high and key >= arr[low] and key <= arr[high]:

        # If there is only one element
        if low == high:
            if arr[low] == key:
                return low
            return -1

        # Calculate probe position
        pos = low + ((key - arr[low]) * (high - low)) // (arr[high] - arr[low])

        # Check if the key is found
        if arr[pos] == key:
            return pos

        # If key is larger, search in the right part
        if arr[pos] < key:
            low = pos + 1
        # If key is smaller, search in the left part
        else:
            high = pos - 1

    return -1


# Main Program
n = int(input("Enter the number of elements: "))

print("Enter the elements in sorted order:")
arr = list(map(int, input().split()))

key = int(input("Enter the element to search: "))

result = interpolation_search(arr, key)

if result != -1:
    print(f"Element found at index {result}")
else:
    print("Element not found")
