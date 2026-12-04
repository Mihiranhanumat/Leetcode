class Solution:
    def search(self, nums, target):
        left, right = 0, len(nums) - 1
        #beech wala nikalkr then dono side se compare krte jayenge 
        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            # Left half is sorted
            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]: #if target left aur mid ke beech me hai 
                    right = mid - 1
                else:
                    left = mid + 1
            # Right half is sorted
            else:
                if nums[mid] < target <= nums[right]:#if target mid aur right ke beech me hai 
                    left = mid + 1
                else:
                    right = mid - 1

        return -1

        