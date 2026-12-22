class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        left, right, = 0, len(matrix)-1
        while left < right:
            for i in range(right-left):
                top, bottom = left, right

                #save the topleft
                topleft = matrix[top][left + i]

                #move bottomleft into topleft
                matrix[top][left + i] = matrix[bottom - i][left]

                #move bottom right into bottom left
                matrix[bottom - i][left] = matrix[bottom][right-i]

                #move top right to bottom right
                matrix[bottom][right-i] = matrix[top+i][right]

                #move topleft to top right
                matrix[top+i][right] = topleft

            right -= 1
            left += 1