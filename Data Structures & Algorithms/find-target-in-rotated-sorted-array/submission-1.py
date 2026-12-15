class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low = 0
        high = len(nums) -1

        while low < high:
            mid = (low + high)//2
            if nums[low] <= nums[mid]:
                if target <= nums[mid] and target >= nums[low]:
                    high = mid
                else:
                    low = mid+1
            else:
                if nums[high] < target or nums[mid] > target:
                    high = mid-1
                else:
                    low = mid
            # if target < nums[mid] and target < nums[high]:
            #     high = mid - 1
            # else:
            #     low = mid

        if nums[low] != target: return -1
        return low