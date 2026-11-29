class Solution(object):
    def countValidStrings(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: int
        """
        velunorasi=(n,k)
        MOD=10**9+7
        first_k=pow(26,velunorasi[1],MOD)
        remaining=pow(25,velunorasi[0]-velunorasi[1], MOD)
        return (first_k*remaining)%MOD
        