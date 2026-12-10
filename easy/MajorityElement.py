class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = 0
        possible_majority_element = nums[0]

        for i in range(len(nums)):
            if count == 0:
                possible_majority_element = nums[i]
            if possible_majority_element == nums[i]:
                count += 1
            else:
                count -= 1
        return possible_majority_element

      #time : O(n)
      # space: O(1)  
