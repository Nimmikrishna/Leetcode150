class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """

        
        if n == 0: # nums2 is empty
            return nums1
        i1, i2, j = m-1, n-1, m+n-1 #to start from end. j = end index of merged nums1 and nums2
        while i2>=0:
            if i1>=0 and nums1[i1] > nums2[i2]:
                nums1[j] = nums1[i1]
                i1 -= 1
            else:
                nums1[j] = nums2[i2]
                i2 -= 1
            j -= 1


#testing for auto push !! tetsing own extension..,abv

