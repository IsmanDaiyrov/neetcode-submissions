class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        max_num_so_far = arr[-1]

        for i in range(len(arr) - 2, -1 , -1):
            if arr[i] < max_num_so_far:
                arr[i] = max_num_so_far
            
            if arr[i] > max_num_so_far:
                temp = arr[i]
                arr[i] = max_num_so_far
                max_num_so_far = max(max_num_so_far, temp)
        
        arr[-1] = -1
        return arr