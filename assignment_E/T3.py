def count_inversions(arr: list):
    if len(arr) <= 1:
        return arr, 0
    mid = len(arr) // 2
    left, x = count_inversions(arr[:mid])
    right, y = count_inversions(arr[mid:])
    merged, inv = [], x + y
    i, j = 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
            inv += len(left) - i
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged, inv


while True:
    N = int(input())
    if N == 0:
        break

    nums = list(map(int, input().split()))
    ans = count_inversions(nums)[1]

    print(ans)
