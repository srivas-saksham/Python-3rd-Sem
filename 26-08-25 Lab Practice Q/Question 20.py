# Question 20: Split a List into Chunks of Size N

data = [1,2,3,4,5,6,7,8]
n = 3

chunks = [data[i:i+n] for i in range(0, len(data), n)]
print(chunks)   # [[1,2,3], [4,5,6], [7,8]]
