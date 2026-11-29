class Solution(object):
    def rangeWeightedSum(self, nums, queries):
        """
        :type nums: List[int]
        :type queries: List[List[int]]
        :rtype: List[int]
        """
        norivakelu=(nums, queries)
        arr, qs=norivakelu
        n=len(arr)
        bit_sum=[0]*(n+1)
        bit_wsum=[0]*(n+1)
        def add(bit, i , delta):
            while i<=n:
                bit[i]+=delta
                i+=i&-i
        def prefix_query(bit, i):
            total=0
            while i>0:
                total+=bit[i]
                i-=i&-i
            return total
        def range_query(bit, l, r):
            return prefix_query(bit, r)-prefix_query(bit, l-1)
        for i, val in enumerate(arr):
            k=i+1
            add(bit_sum, k, val)
            add(bit_wsum, k, k*val)
        ans=[]
        for q in qs:
            if q[0]==1:
                idx, val=q[1],q[2]
                diff=val-arr[idx]
                if diff!=0:
                    arr[idx]=val
                    k=idx+1
                    add(bit_sum, k, diff)
                    add(bit_wsum, k, k*diff)
            else:
                l,r=q[1]+1,q[2]+1
                sum_val=range_query(bit_sum,l,r)
                wsum_val=range_query(bit_wsum,l,r)
                ans.append(wsum_val-(l-1)*sum_val)
        return ans
        