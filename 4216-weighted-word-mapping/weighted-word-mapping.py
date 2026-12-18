class Solution:
    def mapWordWeights(self, words: List[str], weights: List[int]) -> str:
        alpha = ['a' , 'b' , 'c' , 'd' , 'e' , 'f' , 'g' ,'h', 'i' , 'j' , 'k' , 'l' , 'm' , 'n' , 'o' ,
        'p' , 'q' , 'r' , 's' , 't' , 'u' , 'v' , 'w' , 'x' , 'y' ,'z']
        alpha.reverse()
        final = []
        for i in range(len(words)):
            s = words[i]
            res = []
            score = 0
            for j in range(len(s)):
                ind = ord(s[j]) - ord('a')
                score += weights[ind]
            x = score % 26
            y = alpha[x]
            final.append(y)
        res = ''.join(final)
        return res

         