class Sorts(object):

    # Merge sort O(nlogn)
    def mergesortMy(self, nums = [1]):

        # check if we have som,ething to sort
        if len(nums) <= 1:
            return nums

        # devide array into 2 hals
        mid = len(nums) // 2
        half_left = nums[:mid]
        half_right = nums[mid:]

        # continue to devide until there's only 2 elements
        sorted_left = self.mergesortMy(half_left)
        sorted_right = self.mergesortMy(half_right)

        # sort and 
        return self.concatArr(sorted_left, sorted_right)
    
    # sort and add two arrays
    def concatArr(self, left, right):
        result = []
        i = j = 0

        while i < len(left) and j < len(right):
            if left[i] <= right[i]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1


        while i < len(left):
            result.append(left[i])
            i += 1

        while j < len(right):
            result.append(right[j])
            j += 1 
        return result
    
    # quicksort O(nlogn) - O(n^2)
    def quicksortMy(self, nums = [1]):

        if len(nums) <= 1:
            return nums
        
        pivo = nums[len(nums) // 2]
        
        left = [x for x in nums if x < pivo]
        middle = [x for x in nums if x == pivo]
        right = [x for x in nums if x > pivo]

        return self.quicksortMy(left) + middle + self.quicksortMy(right)