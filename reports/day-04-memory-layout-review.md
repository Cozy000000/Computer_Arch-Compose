# Day 4 Review: Memory Layout

## Concepts I Can Explain

- 一维数组元素地址：

  ```text
  address(a[i]) = base(a) + i * sizeof(element)
  ```

- C 二维数组使用 row-major 布局：

  ```text
  address(a[i][j]) = base(a) + (i * column_count + j) * sizeof(element)
  ```

- Little endian 将最低有效字节放在最低内存地址。
- 结构体会加入 padding 以满足字段 alignment，并保证结构体数组中的每个元素正确对齐。

## Worked Examples

### One-Dimensional Array

`int numbers[20]` 从 `0x2000` 开始，`int` 占 4 bytes：

```text
address(numbers[6]) = 0x2000 + 6 * 4
                    = 0x2000 + 0x18
                    = 0x2018
```

### Two-Dimensional Array

`int matrix[5][10]` 从 `0x2000` 开始：

```text
address(matrix[3][7]) = 0x2000 + (3 * 10 + 7) * 4
                      = 0x2000 + 0x94
                      = 0x2094
```

### Struct Padding

```c
struct Data {
    char a;
    int b;
    char c;
};
```

典型布局：

```text
offset 0:     a
offset 1-3:   padding
offset 4-7:   b
offset 8:     c
offset 9-11:  trailing padding
sizeof(struct Data) = 12
```

最初预测为 6 bytes，只计算了字段大小。修正后的模型还考虑 `int` 的 4-byte alignment
和结构体数组中下一个元素的对齐。

## Closed-Notes Review

1. 为什么 `sizeof(struct)` 可能大于字段大小之和？
2. 为什么结构体末尾也可能存在 padding？
3. `0x12345678` 在 little-endian 内存中的四个字节按低地址到高地址如何排列？
4. 为什么按行遍历大型 C 二维数组通常比按列遍历快？

