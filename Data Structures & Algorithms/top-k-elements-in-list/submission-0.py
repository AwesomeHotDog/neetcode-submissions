class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        seen = {}

        for num in nums:
            if num in seen:
                seen[num] += 1
            else:
                seen[num] = 1
        
        numbers = []
        for i in range(k):
            largest = max(seen, key = seen.get)
            numbers.append(largest)
            seen[largest] = 0

        return numbers

            

        