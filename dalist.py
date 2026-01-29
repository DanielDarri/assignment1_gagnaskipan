from fixarray import FixedSizeArray
import collections
from collections.abc import Iterable

class DAList:
    """
         Dynamic array (mimicking most of Python's list behavior).
    """

    ##############################################################################################################
    # Part 1 section
    ##############################################################################################################

    def __init__(self, capacity: int = 4):
        """
        Constructor
        Time complexity: O(n)?
        :param capacity:
        """
        if capacity <= 0:
            raise ValueError("Capacity must be more than 0")
        
        self.__capacity = capacity
        self.__size = 0
        self.__array = FixedSizeArray(capacity)
        self._iter_index = 0

    def __len__(self) -> int:
        """
        Returns the number of elements in the array ( ... = len(A))
        Time Complexity: O(1)?
        :return: number of elements
        """
        
        return self.__size

    def __getitem__(self, index: int):
        """
        Accessing an element at given index (... = A[index]).
        Time complexity: O(1)?
        :param index
        :return Element at index (exception if index is out of range)
        """
        if index < 0 or index >= self.__size:
            raise IndexError("Index out of range")
        
        return self.__array[index]

    def __setitem__(self, index: int ,value: object):
        """
        Updating an element at given index (A[index] = value).
        Time complexity: O(1)?
        :param index:
        """
        if index < 0 or index >= self.__size:
            raise IndexError("Index out of range")
    
        self.__array[index] = value    

    def __str__(self):
        """
        Returns a string representation of the array, e.g, [1, 2, 3] (str(A))
        Time complexity: O(n)?
        :return: string representation
        """
        elements = [str(self.__array[i]) for i in range(self.__size)]
        return "[" + ", ".join(elements) + "]"

    def __delitem__(self, index: int):
        """
        Delete an element at given index (del A[index]).
        Time complexity: O(n)?
        :param index
        """
        if index < 0 or index >= self.__size:
            raise IndexError("Index out fo range")
        
        for i in range(index, self.__size - 1):
            self.__array[i] = self.__array[i + 1]

        self.__array[self.__size - 1] == None
        self.__size -= 1
        

    def __iter__(self):
        """
        Implemented as part of the iterator interface to allow: for ... in A
        Time complexity: O(1)?
        :return self
        """
        self._iter_index = 0
        return self

    def __next__(self):
        """
        Implemented as part of the iterator interface to allow: for ... in A
        Time complexity: O(1)?
        :return the element at index self.__index (exception if out of range)
        """

        return

    def clear(self):
        """
        Clears the array. Ensure you clear the references to the cleared object (such that the garbage collector
        can reclaim them).
        Time complexity: O(n)?
        """
        self.__array = DAList()
        self.__size = 0

    def count(self, value: object):
        """
        Counts the number of times an element 'value' appears in the list.
        Time complexity: O(n)?
        :return: number of times value appears
        """
        return value

    def index(self, value: object):
        """
        Returns the index of the first occurrence of element 'value' in the array, or raises ValueError if not found.
        Time complexity: O(n)?
        :param value: The value to look for
        :return:  index of first occurrence in list
        """
        for i in range(self.__size):
            if self.__array[i] == value:
                return i
            
        raise ValueError(f"{value} is not in list")

    def insert(self, index: int, value: object):
        """
        Inserts the element 'value' at position index in the array (shifting the subsequent items).
        Time complexity: O(n)?
        :param index: position where to append the element.
        :param value: element to append
        """
        if index < 0 or index >= self.__size:
            raise IndexError("Index out of range")
        
        if self.__size == self.__capacity:
            self._new_size(2 * self.__capacity)
        
        for i in range(self.__size, index -1):
            self.__array[i] = self.__array[i - 1]

        self.__array[index] = value
        self.__size += 1

    def reverse(self):
        """
        Reverses the array 'in place', e.g. [1, 2, 3] becomes [3, 2, 1].
        Time complexity: O(n)?
        """
        


    ##############################################################################################################
    # Part 2 section
    ##############################################################################################################

    def append(self, value: object):
        """
        Appends the element 'value' to the end of the array. Doubles the capacity of the array
        if it is already full before inserting an element.
        Time complexity: ?
        :param value: element to append
        """
        ...

    def copy(self):
        """
        Returns a shallow copy of the array.
        Time complexity: ?
        :return: copy of array
        """
        ...

    def extend(self, iterable: collections.abc.Iterable):
        """
        Extends the array with the elements from iterable.
        Time complexity: ?
        :param iterable: An iterable object (e.g., a list)
        """
        ...

    def pop(self, index: int):
        """
        Remove the element at a given index from the array
        Time complexity: ?
        :param index: position of element to remove
        """
        ...

    def remove(self, value: object):
        """
        Removes the first occurrence of element 'value' in the array, or raises ValueError if not found.
        Time complexity: ?
        :param value: The value to remove
        """
        ...
        raise ValueError(f"{value} is not in list")



