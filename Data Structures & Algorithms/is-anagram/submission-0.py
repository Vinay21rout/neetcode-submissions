class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        else:
            store=dict()
            store1=dict()
            for i in range(len(s)):
                store[s[i]]=store.get(s[i],0)+1
            for i in range(len(t)):
                store1[t[i]]=store1.get(t[i],0)+1
            for i,j in store1.items():
                if not store.get(i) or not store[i]==j:
                    return False
            return True
            