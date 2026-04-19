from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Use Prefx and Postfix arrays
        l = len(nums)
        postfix = [1] * l
        prefix = [1] * l
        out = [1] * l

        # compute prefix array
        for i in range(l):
            if i == 0: # beginning and end of array
                prefix[i] = nums[i] * 1
            else:
                prefix[i] = nums[i] * prefix[i-1]

        # compute postfix array
        i = l - 1
        postfix[i] = nums[i]
        i = i - 1
        while i >= 0:
            postfix[i] = nums[i] * postfix[i+1]
            i = i - 1

        # compute output array
        for i in range(l):
            if i == 0:
                out[i] = 1 * postfix[i+1]
            elif i == (l-1):
                out[i] = 1 * prefix[i-1]
            else:
                out[i] = prefix[i-1] * postfix[i+1]
        return out


if __name__ == "__main__":
    s = Solution()
    print(s.productExceptSelf(nums=[1, 2, 3, 4]))
    print(s.productExceptSelf([-1,0,1,2,3]))