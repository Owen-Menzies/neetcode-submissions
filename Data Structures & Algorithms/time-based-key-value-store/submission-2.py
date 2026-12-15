class TimeMap:

    def __init__(self):
        self.dic = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.dic.setdefault(key,[])
        self.dic[key].append([timestamp,value])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.dic: return ""
        nums = self.dic[key]
        low = 0
        high = len(nums)-1
        while low < high:
            mid = (low+high+1) // 2
            if nums[mid][0] > timestamp:
                high = mid-1
            else:
                low = mid
        if nums[low][0] > timestamp: return ""
        return nums[low][1]
