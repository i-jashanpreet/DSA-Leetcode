class Solution:
    def assignUmbrella(self, rain: list[int]) -> list[str]:
        n =len(rain)
        a = 0
        b = 0
        ans = []
        for i in range(n):
            if rain[i]==0:
                ans.append("None")
            elif i+1<n and rain[i+1]==1:
                if a<=b:
                    ans.append("Alice")
                    a+=1
                else:
                    ans.append("Bob")
                    b+=1
            else:
                ans.append("Bob")
                b+=1
        return ans
        