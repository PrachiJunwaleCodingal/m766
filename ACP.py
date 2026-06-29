def process_array(arr, target):
    if not arr:
        return None

    # 1. Track array sums
    total_sum = sum(arr)
    print(f"Total Array Sum: {total_sum}")

    # 2 & 3. Check balance & find equilibrium point
    # An equilibrium point is an index where the left sum equals the right sum
    left_sum = 0
    equilibrium_index = -1
    for i, num in enumerate(arr):
        right_sum = total_sum - left_sum - num
        if left_sum == right_sum:
            equilibrium_index = i
            break
        left_sum += num
    print(f"Equilibrium Index: {equilibrium_index}")

    # 4. Grow a subarray window to search for a target sum
    # Using the two-pointer (sliding window) approach for O(N) efficiency
    start = 0
    current_window_sum = 0
    target_found = False

    for end in range(len(arr)):
        current_window_sum += arr[end]

        # Shrink the window from the left if it exceeds the target
        while current_window_sum > target and start <= end:
            current_window_sum -= arr[start]
            start += 1

        if current_window_sum == target:
            print(f"Target {target} found! Subarray is from index {start} to {end}: {arr[start:end+1]}")
            target_found = True
            break
    
    if not target_found:
        print(f"Target {target} not found via window growth.")
    
    return equilibrium_index


numbers = [1, 3, 5, 2, 2]
target_value = 10
process_array(numbers, target_value)
