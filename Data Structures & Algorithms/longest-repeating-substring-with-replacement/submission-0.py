class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        countf = {} #letter -> freq

        l = 0
        r = 0
        maxlength = 1
        windowlength = 1

        countf[s[0]] = 1

        while r < len(s):
            windowlength = r -l + 1
            #max length:
            max_charlength = max(countf.values())

            if (windowlength - max_charlength) <= k:
                maxlength = max(maxlength, windowlength)
                r += 1

                if r < len(s):
                    if s[r] not in countf:
                        countf[s[r]] = 1
                    else:
                        countf[s[r]] += 1
            else:
                countf[s[l]] -= 1
                l += 1
        
        return maxlength