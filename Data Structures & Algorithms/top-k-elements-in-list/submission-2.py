class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # Method Hash Map + Bucket Sort

        # creating a Dictionary
        # count stores the elements with freq
        count = {}

        # we need to create a list that to store 
        # we create length +1 because the maximum freq if all elements are same would be len+1
        freq =[[] for i in range(len(nums)+ 1)]

        # now we need to store them into the dictionary 
        for i in nums:
            count[i] = 1 + count.get(i, 0)
        
        # map them into the list 
        for j, cnt in count.items():
            freq[cnt].append(j)
        
        # now we need to bring the sorting algo 
        # reverse the list and get the K most elements alone 
        res = []
        for elements in range(len(freq)-1, 0, -1):
            # since each bucket contains more than one element we go for nested loop
            for i in freq[elements]:
                res.append(i)
                
                if len(res) == k:
                    return res
        
        