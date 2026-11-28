import numpy as np

def create_arrays():
    arr1d = np.array([1, 2, 3, 4])
    arr2d = np.array([[1, 2], [3, 4]])
    arr3d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

    print("1D Array:\n", arr1d, "Dim:", arr1d.ndim, "Shape:", arr1d.shape, "Type:", arr1d.dtype)
    print("\n2D Array:\n", arr2d, "Dim:", arr2d.ndim, "Shape:", arr2d.shape)
    print("\n3D Array:\n", arr3d, "Dim:", arr3d.ndim, "Shape:", arr3d.shape)
    return arr2d

def array_operations(arr2d):
    print("\n--- Element-wise Operations ---")
    print("Add 5:\n", arr2d + 5)
    print("Multiply by 2:\n", arr2d * 2)

    print("\n--- Statistical Functions ---")
    print("Sum:", arr2d.sum())
    print("Mean:", arr2d.mean())
    print("Max:", arr2d.max())
    print("Min:", arr2d.min())
    print("Standard Deviation:", round(arr2d.std(), 2))

    print("\n--- Slicing ---")
    print("Row 0:", arr2d[0, :])
    print("Column 1:", arr2d[:, 1])

def reshape_and_broadcast():
    print("\n--- Reshaping & Broadcasting ---")
    arr = np.arange(1, 7)
    reshaped = arr.reshape((2, 3))
    print("Reshaped (2x3):\n", reshaped)
    print("Flattened with ravel():", reshaped.ravel())

    scalar_broadcast = reshaped + 10
    print("Broadcasting (+ 10):\n", scalar_broadcast)

def math_operations():
    print("\n--- Mathematical Operations ---")
    vals = np.array([1, 4, 9, 16])
    print("Square root:", np.sqrt(vals))
    print("Exponential:", np.exp(np.array([1, 2])))
    print("Logarithm:", np.log(np.array([1, 10])))

    m1 = np.array([[1, 2], [3, 4]])
    m2 = np.array([[2, 0], [1, 2]])
    print("Matrix Multiplication (np.dot):\n", np.dot(m1, m2))

def main():
    arr2d = create_arrays()
    array_operations(arr2d)
    reshape_and_broadcast()
    math_operations()

if __name__ == "__main__":
    main()
