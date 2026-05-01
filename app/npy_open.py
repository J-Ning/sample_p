import numpy as np

arr = np.load("app/embeddings.npy")

print(type(arr))
print(arr.shape)
print(arr.dtype)
print(arr[0])
