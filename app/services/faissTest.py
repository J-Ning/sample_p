import numpy as np
import faiss

vectorData = np.array([
    [1,2,3,4],
    [2,3,4,5],
    [10,10,10,10],
    [11,11,11,11],
    [0,1,0,1],
], dtype = "float32")

d = vectorData.shape[1]  # numbers of col
index = faiss.IndexFlatL2(d) # index type: Flat, L2 = find the smallest squared distance to your query

index.add(vectorData)

# getting a vector Test
query = np.array([[1.2,2.1,3.0,4.1]], dtype="float32")
# search for nearest neighbors
D,I = index.search(query, k=3)

print(query)
print(index.ntotal)
print("index: ", I)
print("distance: ", D)
