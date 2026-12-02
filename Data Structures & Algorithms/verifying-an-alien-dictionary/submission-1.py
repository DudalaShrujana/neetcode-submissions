class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        order_map = {char: i for i, char in enumerate (order)}
        def is_ordered(w1, w2):
            
               
        
            for j in range(len(w1)):
                if j == len(w2):
                    return False
            
                if w1[j] != w2[j]:

                    return order_map[w1[j]] < order_map[w2[j]]
                    
            return True
        for i in range(len(words) - 1):
                if not is_ordered(words[i], words[i + 1]):
                    return False

                
        return True
        