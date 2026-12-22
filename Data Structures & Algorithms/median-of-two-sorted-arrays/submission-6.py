class Solution:
    def findMedianSortedArrays(self, A: List[int], B: List[int]) -> float:
        if len(A) > len(B):
            A, B = B, A
        m, n = len(A), len(B)
        half = (m + n + 1) // 2
        lo, hi = 0, m

        while True:
            i = (lo + hi) // 2
            j = half - i
            Aleft  = A[i-1] if i > 0 else float("-inf")
            Aright = A[i]   if i < m else float("inf")
            Bleft  = B[j-1] if j > 0 else float("-inf")
            Bright = B[j]   if j < n else float("inf")

            if Aleft > Bright:
                hi = i - 1
            elif Bleft > Aright:
                lo = i + 1
            elif (m + n) % 2:
                return max(Aleft, Bleft)
            else:
                return (max(Aleft, Bleft) + min(Aright, Bright)) / 2