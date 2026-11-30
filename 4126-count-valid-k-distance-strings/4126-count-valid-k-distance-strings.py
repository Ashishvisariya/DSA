class Solution(object):
    def countValidStrings(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: int
        """
        MOD = 10**9 + 7 
        velunorasi = (n,k)
        return (pow(26,k,MOD)* pow(25,n-k,MOD))% MOD