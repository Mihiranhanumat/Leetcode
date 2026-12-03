class Solution(object):
    def searchRange(self, nums, target):
        if nums==[]:
            return [-1,-1]
        
        def LB(nums,target):
            left = 0 
            right = len(nums)-1

       
            while left<=right:
                mid = (right+left)//2

                if nums[mid]>=target:
                    right = mid-1
                else:
                    left=mid+1
                
            
            return left

        def UB(nums,target):
            left = 0 
            right = len(nums)-1

       
            while left<=right:
                mid = (right+left)//2

                if nums[mid]<=target:
                    left=mid+1 
                else:
                    right=mid-1
            
            return right

        first = LB(nums, target)
        last = UB(nums, target)

        if first >= len(nums) or first > last or nums[first] != target or nums[last] != target:
            return [-1, -1]

        return [first, last]

        