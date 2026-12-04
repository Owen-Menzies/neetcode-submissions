
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        if len(heights) == 0:
            return 0

        biggest_found = heights[0]
        rectangles = [[heights[0], 0]]
        heights.append(0)

        for i in range(1, len(heights)):
            val = heights[i]
            if rectangles[-1][0] < val:
                rectangles.append([val, i])
            elif rectangles[-1][0] > val:

                while len(rectangles) > 0 and rectangles[-1][0] > val:
                    biggest_found = max(biggest_found, rectangles[-1][0] * (i - rectangles[-1][1]))
                    if len(rectangles) >= 2:
                        if rectangles[-2][0] > val:
                            rectangles.pop()
                        else:
                            rectangles[-1][0] = val
                    else:
                        rectangles[-1][0] = val


        return biggest_found
