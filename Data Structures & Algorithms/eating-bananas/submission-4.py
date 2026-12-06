class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # goal: returning the min interger k such that we can eat all bananas 
        # in h hours. 
        # constraint: cant eat from more than one pile in same hour
        # k = bananas per hour
        # l = 1, r = max pile
        # 1, 2, 3, 4, .... 9
        # piles = [0,0,0,1], h = 9
        # binary search to find correct rate
        # go left -> if we found correct rate, and we want smaller
        # go right -> rate is too small to finish within h hours, need sth bigger

        # algorithm to test rate on piles
        # for each pile, test rate, and we call binary search if needed
        # [0] h = 5, k = 2 time = 10 smallest = 2
        #    i 
        smallest = max(piles)
        l, r = 1, max(piles) 

        while l <= r:
            k = (l + r) // 2
            time = 0
       
            for i in range(len(piles)):
                if time > h:
                    l = k + 1
                    break
                curr = piles[i]
                time += math.ceil(curr/k)


            if time <= h:
                smallest = min(smallest, k)
                r = k - 1
            else:
                l = k + 1
            
        return smallest


        


