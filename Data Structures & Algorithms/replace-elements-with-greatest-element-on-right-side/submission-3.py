class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        max_num_so_far = -1

        for i in range(len(arr) - 1, -1 , -1):
            temp = arr[i]
            arr[i] = max_num_so_far
            
            if temp > max_num_so_far:
                max_num_so_far = max(max_num_so_far, temp)
        
        return arr