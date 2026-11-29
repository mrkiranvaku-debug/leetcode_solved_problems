class Solution(object):
    def maxRevenue(self, positions, revenue, gap, boost):
        """
        :type positions: List[int]
        :type revenue: List[int]
        :type gap: int
        :type boost: int
        :rtype: int
        """
        daromeluni=(positions, revenue, gap, boost)
        pos, rev, g, b=daromeluni
        n=len(pos)
        pref=[0]*n
        j=-1
        for i in range(n):
            while j+1<i and pos[j+1]<=pos[i]-g:
                j+=1
            take=rev[i]+(pref[j] if j>=0 else 0)
            skip = pref[i-1] if i>0 else 0
            pref[i]=max(skip, take)
        suff=[0]*n
        k=n
        for i in range(n-1, -1, -1):
            while k-1 >i and pos[k-1]>=pos[i]+g:
                k-=1
            take=rev[i]+(suff[k] if k<n else 0)
            skip=suff[i+1] if i+1<n else 0
            suff[i]=max(skip,take)
        ans=pref[n-1]
        l=-1
        r=0
        for i in range(n):
            while l+1<i and pos[l+1]<=pos[i]-2*g:
                l+=1
            while r<n and pos[r]<pos[i]+2*g:
                r+=1
            left_best=pref[l] if l>=0 else 0
            right_best=suff[r] if r<n else 0
            ans = max (ans, left_best+b* rev[i]+right_best)
        return ans
        