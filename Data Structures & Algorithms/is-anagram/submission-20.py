class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False
        
        # store the values in a dictionary for one of the strings
        # loop through the T STRING check if the values is present, if yes  reduce it by one and if not return false
        container = {}
        for i in s:
            if i in container:
                container[i] = container[i] + 1
            else:
                container[i]= 1
        
        for j in t:
            #if J not in container or if the count of j is zero
            if j not in container or container[j]==0: 
                return False
            container[j]= container[j]-1

        return True