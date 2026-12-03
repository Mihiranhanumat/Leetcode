class Solution(object):
    def isAnagram(self, s, t):
        frequency1={}
        frequency2={}
        for i in s:
            if i in frequency1:
                frequency1[i]+=1
            else:
                frequency1[i] = 1
        

        for i in t:
            if i in frequency2:
                frequency2[i]+=1
            else: 
                frequency2[i] =1
        

        if frequency1 == frequency2:
            return True
        else:
            return False
        