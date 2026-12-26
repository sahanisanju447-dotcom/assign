#----------------------------------------Dtype & Type Conversion----------------------------------------
print("\n----------------------------------------Question Number 1----------------------------------------\n")
#Understanding dtype
#Create a NumPy array containing 10, 20, 30, 40, 50. Display the array and use .dtype to identify the data type of its elements.
import numpy as np
arr1 = np.array([10,20,30,40,50])
print("Array is = ",arr1)
print("Data type is = ",arr1.dtype)
print("\n----------------------------------------Question Number 2----------------------------------------\n")
#create a NumPy array containing 1.5, 2.5, 3.5, 4.5. Display the array and its dtype.
import numpy as np
arr2 = np.array([1.5,2.5,3.5,4.5])
print("The array is = ",arr2)
print("Its data type is= ",arr2.dtype)
print("\n----------------------------------------Question Number 3----------------------------------------\n")
#Create a Boolean NumPy array containing True, False, True, False. Display the array and its dtype.
import numpy as np
arr3 = np.array([True,False,True,False])
print("The array is = ",arr3)
print("Its data type = ",arr3.dtype)
print("\n----------------------------------------Question Number 4----------------------------------------\n")
#Create an integer array and a floating-point array using NumPy. Display the dtype of both arrays and observe the difference.
import numpy as np
arr4 = np.array([10,20,30,40])
arr4b = np.array([10.5,11.5,12.5,13.5])

print("The integer array is = ",arr4)
print("Its data type is = ",arr4.dtype)
print("\n")
print("The float array is = ",arr4b)
print("Its data type is = ",arr4b.dtype)
print("\n----------------------------------------Question Number 5----------------------------------------\n")
#Create the following array: import numpy as np; arr = np.array([100, 200, 300, 400]). Display the array and arr.dtype.
import numpy as np
arr5 = np.array([100,200,300,400])
print(arr5)
print("Its data type is = ",arr5.dtype)
print("\n----------------------------------------Question Number 6----------------------------------------\n")
#Create an array containing decimal values and use .dtype to identify whether NumPy has stored the values using an integer or floating-point representation.
import numpy as np
arr6 = np.array([12.5,13.5,14.5,15.5,16.5])
print("The array is = ",arr6)
print("Its data type is = ",arr6.dtype)
# Numpy store decimal value
print("\n----------------------------------------Question Number 7----------------------------------------\n")
#Create three separate NumPy arrays containing integer values, floating-point values, and Boolean values. Display the dtype of all three arrays
import numpy as np
arr7 = np.array([10,20,30,40,50]) # This is integer array
arr7b = np.array([10.5,11.5,12.5,13.5]) # This is float array
arr7c = np.array([True,False,False,True]) # This is boolean array
print("Integer array is = ",arr7)
print("Its data type is = ",arr7.dtype)
print("\n")
print("Floating array is = ",arr7b)
print("Its data type is = ",arr7b.dtype)
print("\n")
print("Boolean data type is = ",arr7c)
print("Its data type is = ",arr7c.dtype)
print("\n----------------------------------------Question Number 8----------------------------------------\n")
#Create the following array: arr = np.array([25, 50, 75, 100]). Print the Array and Data Type using print() statements.
import numpy as np
arr8 = np.array([25,50,75,100])
print(arr8)
print("Its data type = ",arr8.dtype)
print("\n----------------------------------------Question Number 9----------------------------------------\n")
#Create two NumPy arrays containing the same numerical values, but one using integer values and the other using decimal values.Display their dtypes and compare the results.
import numpy as np
arr9 = np.array([1.2,2.3,3.4,4.5,5.6])
print("Floating array = ",arr9)
print("Its data type is = ",arr9.dtype)
r = arr9.astype(int)
print("Integer  array is = ",r)
print("Its data type = ",r.dtype)
print("\n----------------------------------------Question Number 10----------------------------------------\n")
#Create an array containing [10, 20, 30, 40, 50]. Write a program that displays the array,its dtype, and explains through a comment what the dtype tells you about the array.
import numpy as np
arr10 = np.array([10,20,30,40,50])
print(arr10)# They tells the given input is a integer and memory allocate 64 bytes
print("Its data type = ",arr10.dtype)
