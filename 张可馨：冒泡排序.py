Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> def bubble_sort(arr):
...     n = len(arr)
...     for i in range(n):
...         for j in range(0, n - i - 1):
...             if arr[j] > arr[j + 1]:
...                 arr[j], arr[j + 1] = arr[j + 1], arr[j]
...     return arr
... 
... 
... if __name__ == "__main__":
...     test_list = [64, 34, 25, 12, 22, 11, 90]
...     bubble_sort(test_list)
