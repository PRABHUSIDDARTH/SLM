import math
# def dot_product(a, b):
#     # Validate vector lengths
#     if len(a)!= len(b):
#         raise ValueError("Invalid Vector Dimensions")    
#     total=0
#     for left, right in zip(a,b):
#        total+=left*right     
    
#     return total
    

# def neuron(inputs, weights, bias):
#     # Reuse your dot_product function
#     z = dot_product(inputs,weights)
#     # Add bias
#     z+=bias
#     # Return the result
#     return z



class Vector:

    def __init__(self, values):
        self.values = values

    def dot(self, other):
        if len(self.values)!= len(other.values):
            raise ValueError("Invalid Vector Dimensions")    
        total=0
        for left, right in zip(self.values,other.values):
            total+=left*right     
        return total

    def add(self, other):
        if len(self.values)!= len(other.values):
            raise ValueError("Invalid Vector Dimensions")    
        res=[]
        for i,j in zip(self.values,other.values):
            res.append(i+j)
        return res

    def magnitude(self):
        m=0
        for i in self.values:
            m+=i*i
        m=math.sqrt(m)
        return m

# inputs = [2, 3, 4]
# weights = [0.5, -0.2, 0.1]
# bias = -1
# print(neuron(inputs, weights, bias))

a = Vector([3, 4])
b = Vector([1, 2])

print(a.dot(b))       # 11
print(a.add(b))       # [4, 6]
print(a.magnitude())  # 5.0

def matmul(a, b):
    rows_a = len(a)
    cols_a = len(a[0])

    rows_b = len(b)
    cols_b = len(b[0])

    # 1. Validate dimensions
    if cols_a != rows_b:
        raise ValueError("Invalid DImensions")

    # 2. Initialize result matrix with zeros
    res=[rows_a][cols_b]
    # 3. Iterate through rows of A
    

    # 4. Iterate through columns of B

    # 5. Compute dot product

    # 6. Return result

    pass

