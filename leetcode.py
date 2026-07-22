
def longestOnes(nums, k) -> int:
    ones = 0
    flipped_indices = [] # tuples [index, # ones at that point]
    longest = 0
    for i in range(len(nums)):
        val = nums[i]
        if val == 1:
            ones += 1
            
        else:
            if len(flipped_indices) >= k:
                idx, prev_ones = flipped_indices[0]
                flipped_indices = flipped_indices[1:]
                longest = max(longest, ones, ones-prev_ones)
                ones -= prev_ones
                ones += 1
                flipped_indices.append([i,ones])

            else:
                ones += 1
                flipped_indices.append([i,ones])

    return longest

nums = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1]
k = 3
longestOnes(nums,k)
