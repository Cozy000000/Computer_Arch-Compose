# Roofline on Ice Lake

benchmark 测量 triad `a[i] = b[i] + scalar * c[i]`。每元素约做 2 FLOPs，并产生至少
24 bytes useful traffic，因此 arithmetic intensity 很低。

检查 `objdump` 是否生成 AVX-512，再判断结果受 compute throughput 还是 memory bandwidth
限制。正式实验应添加高 arithmetic-intensity blocked matrix kernel 作为对照。

