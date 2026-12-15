def selection_sort(data):
    """
    选择排序：将传入的可迭代序列按升序排列，返回新列表，不修改原始数据。

    参数:
        data: 可迭代序列（如列表），元素需可相互比较
    返回:
        list: 升序排列后的新列表
    """
    # 1. 复制一份原始数据，后续排序只在副本上操作，保证原列表不被修改
    arr = list(data)
    n = len(arr)

    # 2. 外层循环：控制排序轮次，i 是当前已排序区的末尾下标
    for i in range(n - 1):
        # 假设未排序区间的第一个元素就是最小值，记录它的下标
        min_index = i

        # 3. 内层循环：在未排序区间 [i+1, n-1] 中寻找真正的最小值下标
        for j in range(i + 1, n):
            # 找到比当前最小值更小的元素，更新最小值下标
            if arr[j] < arr[min_index]:
                min_index = j

        # 4. 将本轮找到的最小值，与未排序区第一个位置（下标 i）的元素交换
        # 若 min_index 本来就等于 i，交换也不会出错
        arr[i], arr[min_index] = arr[min_index], arr[i]

    # 5. 返回排序后的新列表
    return arr


if __name__ == "__main__":
    # 测试案例 1：普通无序序列
    list1 = [64, 25, 12, 22, 11]
    print("普通无序序列：", selection_sort(list1))
    print("原列表是否被修改：", list1)  # 验证原始数据未被改动

    # 测试案例 2：已经有序的序列（升序）
    list2 = [1, 2, 3, 4, 5]
    print("已经有序序列：", selection_sort(list2))

    # 测试案例 3：逆序序列（降序）
    list3 = [5, 4, 3, 2, 1]
    print("逆序序列：", selection_sort(list3))

    # 测试案例 4：包含重复元素的序列
    list4 = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
    print("含重复元素序列：", selection_sort(list4))
