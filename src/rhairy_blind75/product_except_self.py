from typing import List


def product_except_self(nums: List[int]) -> List[int]:
    # Use Prefx and Postfix arrays
    length = len(nums)
    postfix = [1] * length
    prefix = [1] * length
    out = [1] * length

    # compute prefix array
    for i in range(length):
        # beginning and end of array
        if i == 0:
            prefix[i] = nums[i] * 1
        else:
            prefix[i] = nums[i] * prefix[i-1]

    # compute postfix array
    i = length - 1
    postfix[i] = nums[i]
    i = i - 1
    while i >= 0:
        postfix[i] = nums[i] * postfix[i+1]
        i = i - 1

    # compute output array
    for i in range(length):
        if i == 0:
            out[i] = 1 * postfix[i+1]
        elif i == (length - 1):
            out[i] = 1 * prefix[i-1]
        else:
            out[i] = prefix[i-1] * postfix[i+1]
    return out
