def find_min_max(arr, left=0, right=None):
    if right is None:
        right = len(arr) - 1

    if left == right:
        return (arr[left], arr[left])

    if right - left == 1:
        if arr[left] < arr[right]:
            return (arr[left], arr[right])
        return (arr[right], arr[left])

    mid = (left + right) // 2
    min1, max1 = find_min_max(arr, left, mid)
    min2, max2 = find_min_max(arr, mid + 1, right)

    return (min(min1, min2), max(max1, max2))


print(find_min_max([1, 2, 3, 4, 5]))
print(find_min_max([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))
print(find_min_max([10, 9, 8, 7, 6, 5, 4, 3, 2, 1]))
print(find_min_max([42]))
print(find_min_max([3, -1, 7, 0, -5, 12, 8]))
