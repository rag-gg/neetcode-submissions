class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dictnums = {}
        for i in nums:
            if i in dictnums:
                dictnums[i] += 1;
            else:
                dictnums[i] = 1;
        sortedd = sorted(dictnums.items(),key=lambda item: item[1])
        result = []


        while k > 0:
            result.append(sortedd[-k][0])
            k = k - 1
            print(result)
        return result