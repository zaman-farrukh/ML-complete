import numpy as np

a = np.array([1, 2, 3, 4, 5])
m = np.array([[1, 2, 3], [4, 5, 6]])

# print(a.dtype)
# print(m.shape)
# print(m.ndim)
# print(m.size)
# print(np.zeros((2, 3)))
# print(np.ones(3))
# print(np.array([1, 2, 2.5]).dtype)
# print(np.random.default_rng(42))

# INDEXING AND SLICING

arr = np.arange(1, 13).reshape(4, 3)
print("Original Array:\n", arr)

print("Shape:", arr.shape)
print("Dtype:", arr.dtype)

print(f"Index: {arr[0,0]}")
print(f"Index: {arr[0,2]}")
print(arr[1, :])
print(arr[3, 2])

# Boolean Indexing (Filtering)
print(arr [arr>6])
print("**********************************************")
# print(arr)
# print(arr[0:2])
# print(arr[1,1])
# print(arr[:])

# Aggregates and Axis Arguments
print("**********************************")

# print(arr)
# print(f"Sum of array: {arr.sum()}")
# print(arr.sum(axis=0))
# print(arr.mean())
# print(np.median(arr))
# print(arr.min())
# print(arr.max())