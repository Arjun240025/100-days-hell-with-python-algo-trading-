import numpy as np

# Define two 2x2 matrices
A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

# Convert Python lists to NumPy arrays
A_arr = np.array(A)
B_arr = np.array(B)

# 1. Matrix Addition
add_result = A_arr + B_arr
print("Addition:\n", add_result)

# 2. Matrix Subtraction
sub_result = A_arr - B_arr
print("\nSubtraction:\n", sub_result)

# 3. Dot Product (Matrix Multiplication)
dot_result = np.dot(A_arr, B_arr)
print("\nDot Product:\n", dot_result)