def max_sliding_window(nums, k):
  
    if not nums or k == 0:
        return []
    if k == 1:
        return nums[:] 

    dq = deque() 
    result = []

    for i, val in enumerate(nums):
        
        while dq and dq[0] <= i - k:
            dq.popleft()

        
        while dq and nums[dq[-1]] < val:
            dq.pop()

        
        dq.append(i)

        if i >= k - 1:
            result.append(nums[dq[0]])

    return result


nums = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3
print(max_sliding_window(nums, k)) 
