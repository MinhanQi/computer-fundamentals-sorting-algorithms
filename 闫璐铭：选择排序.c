#include <stdio.h>

// 选择排序函数
void selectionSort(int arr[], int n)
{
    int i, j, minIndex, temp;
    for (i = 0; i < n - 1; i++)
    {
        minIndex = i;
        for (j = i + 1; j < n; j++)
        {
            if (arr[j] < arr[minIndex])
            {
                minIndex = j;
            }
        }
        if (minIndex != i)
        {
            temp = arr[i];
            arr[i] = arr[minIndex];
            arr[minIndex] = temp;
        }

        printf("第%d轮排序结果：", i+1);
        for(int k=0;k<n;k++){
            printf("%d ", arr[k]);
        }
        printf("\n");
    }
}

int main()
{
    int a[] = {8, 3, 5, 4, 7, 6, 1, 2};
    int len = sizeof(a) / sizeof(a[0]);
    printf("原始数组：");
    for(int k=0;k<len;k++) printf("%d ", a[k]);
    printf("\n\n");

    selectionSort(a, len);

    printf("\n最终有序数组：");
    for(int k=0;k<len;k++) printf("%d ", a[k]);
    return 0;
}
