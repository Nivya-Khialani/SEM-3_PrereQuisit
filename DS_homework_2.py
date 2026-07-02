#E-Commerce Price Filter (Lower Bound using Binary Search)
# Binary Search - First product price >= 50000

price = [25000, 32000, 41000, 50000, 55000, 70000]

target = 50000

low = 0
high = len(price) - 1
ans = -1

while low <= high:
    mid = (low + high) // 2

    if price[mid] >= target:
        ans = mid
        high = mid - 1
    else:
        low = mid + 1

if ans != -1:
    print("First product price >= 50000 is:", price[ans])
else:
    print("No product found")