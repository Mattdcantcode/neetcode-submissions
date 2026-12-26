class Solution:
    def isValid(self, s: str) -> bool:
        st = [] 
        d = { "(":")", "{":"}", "[":"]"} 

        for r in s:
            if r in d.keys():
                st.append(r)
            elif st == []:
                return False
            elif r in d.values():
                
                if d[st.pop()] == r:
                    continue
                else:
                    return False
            else: 
                continue
        if st == []:
            return True
        else:
            return False