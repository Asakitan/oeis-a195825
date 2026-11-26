# 题目、相关已知结果与本证明的范围

查阅日期：2026-11-27。

- Omar E. Pol 在 [OEIS A195825](https://oeis.org/A195825) 于 2012-06-21 明列了关于**每个**正列号的全部平台的奇偶分类猜想；[原始条目](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A195/A195825.seq) 包括计算该表的 GW-BASIC 递推，[A195152](https://oeis.org/A195152) 与 [A057077](https://oeis.org/A057077) 给出递推的移位和符号。[A211970](https://oeis.org/A211970) 的正列号是同一问题。
- [A210843](https://oeis.org/A210843) 重述平台高度。其[原始条目](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A210/A210843.seq) 记有 Vaclav Kotesovec 于 2015 年使用的高度生成函数及“三色分拆数的部分和”这一交叉引用。本文将该既有高度公式与每一有限列的对应平台严格识别；不把生成函数本身当作新公式。
- [A195850](https://oeis.org/A195850) 等单列条目列出了具体平台，并记录模剩余类分拆数的乘积公式。把多边形数递推转成各列的分拆乘积是标准的 [Jacobi 三重积，DLMF 17.8.1](https://dlmf.nist.gov/17.8.E1)。
- 用 A195825、A211970、A210843 和“plateaus / partitions congruent to 0, ±1 / three-colored partitions / gaps consecutive generators”等表述查找等价结论。关于连续生成元数值半群的空隙已有一般结果，例如 [Ramírez Alfonsín, Gaps in semigroups](https://www.sciencedirect.com/science/article/pii/S0012365X07006292)；这部分控制增长的行号，而不计每个有限列中平台的高度。本文用部件的三色编码同时确定有限列平台的区间及高度。
