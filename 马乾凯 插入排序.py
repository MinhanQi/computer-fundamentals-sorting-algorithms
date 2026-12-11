"""插入排序：接收一个整数序列，返回升序排列后的新列表。"""
from typing import Iterable, List


def insertion_sort(values: Iterable[int]) -> List[int]:
    """使用插入排序将整数序列按升序排列。

    参数:
        values: 待排序的整数序列。

    返回:
        排序后的新列表；原序列保持不变。

    算法特性:
        稳定排序；最好时间复杂度 O(n)，平均和最坏 O(n²)。
    """
    result = list(values)  # 复制输入，避免修改调用方的数据

    # 每轮把一个元素插入左侧已经有序的部分
    for i in range(1, len(result)):
        key = result[i]  # 暂存当前待插入元素
        j = i - 1

        # 有序区中比 key 大的元素依次向右移动一格
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1

        # 将 key 放入空出的位置；相等元素不互相越过，保证稳定性
        result[j + 1] = key

    return result


if __name__ == "__main__":
    # 覆盖普通无序、有序、逆序、重复值和空序列
    examples = [
        ([5, 2, 8, 1], [1, 2, 5, 8]),
        ([1, 2, 3, 4], [1, 2, 3, 4]),
        ([4, 3, 2, 1], [1, 2, 3, 4]),
        ([3, 1, 3, 2, 1], [1, 1, 2, 3, 3]),
        ([], []),
    ]

    for source, expected in examples:
        actual = insertion_sort(source)
        assert actual == expected, f"输入 {source}：预期 {expected}，实际 {actual}"
        print(f"{source} -> {actual}")

    # 验证输入列表没有被函数修改
    original = [3, 2, 1]
    insertion_sort(original)
    assert original == [3, 2, 1]
    print("全部示例通过。")
