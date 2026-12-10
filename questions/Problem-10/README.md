Challenge 12: Matrix Rotator

You're building an image-processing utility that works on small grids.

Input Format

A list of lists, e.g. [[1, 2], [3, 4]].

Step 1: Transpose

transpose(matrix) swaps rows and columns.

python
transpose([[1, 2], [3, 4]])        # [[1, 3], [2, 4]]
transpose([[1, 2, 3], [4, 5, 6]])  # [[1, 4], [2, 5], [3, 6]]



Step 2: Rotate 90° Clockwise

rotate(matrix) rotates the matrix a quarter turn clockwise.

python
rotate([[1, 2], [3, 4]])
# [[3, 1], [4, 2]]
Step 3: Rotate N Times

rotate(matrix, times) rotates clockwise times times (default 1). Handle times of 0, and more than 4 (it should cycle).

python
rotate([[1, 2], [3, 4]], 2)
# [[4, 3], [2, 1]]
Step 4: Rotate Counter-Clockwise

Support a direction="ccw" argument.

python
rotate([[1, 2], [3, 4]], 1, direction="ccw")
# [[2, 4], [1, 3]]

Things to think about: a non-square matrix (does rotate even make sense for one? decide and say so), an empty matrix, a 1x1 matrix, how times=4 should behave (full circle — back to original).