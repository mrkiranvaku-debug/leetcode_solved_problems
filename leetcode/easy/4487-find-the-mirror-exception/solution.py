class Solution(object):
    def findMirrorException(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        num_set=set(nums)
        for x in num_set:
            rev=int(str(x)[::-1])
            if rev not in num_set:
                return x
        return -1