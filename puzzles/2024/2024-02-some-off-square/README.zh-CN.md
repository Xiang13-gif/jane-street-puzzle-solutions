# Some Off Square — 中文解答

## 基本资料

- 日期：2024-02-01
- 官方题目：https://www.janestreet.com/puzzles/some-off-square-index/
- 完成状态：verified
- 验证状态：verified
- 验证方法：独立中心/位移变量推导、直接几何测试，以及推导后与官方最终表达式一致
- 题目类型：几何概率、变量代换、精确积分
- 难度：intermediate
- 程序语言：Python

## 原创题目摘要

在单位正方形内独立均匀选取两个点，把它们作为圆的直径端点。求该圆不能完全留在正方形内的概率。本段为原创摘要，不复述完整官方题面。

## 关键观察

- 将两个端点写成 `C+H` 和 `C-H`，其中 `C` 是圆心，`H` 是半直径向量。
- 固定圆心后，允许的 `H` 构成矩形；圆完全在方形内对应其中一个圆盘。
- 剩下的积分只取决于圆心到两对对边的最近距离中较小者。

## 提示

<details><summary>提示一</summary>

把两个端点变换为圆心和半位移后，圆形条件会大幅简化。

</details>

<details><summary>提示二</summary>

令 `T` 为圆心到两对最近边距离的较小者，用生存函数计算 `E[T^2]`。

</details>

## 解题思路

在 `[0,1]^2` 中，令端点为 `X=C+H`、`Y=C-H`。从 `(C,H)` 到 `(X,Y)` 的绝对雅可比（Jacobian）为 `4`。对固定的 `C=(c_x,c_y)`，定义

\[
m_x=\min(c_x,1-c_x),\qquad m_y=\min(c_y,1-c_y),\qquad T=\min(m_x,m_y)。
\]

端点仍在方格内要求 `H` 落在 `[-m_x,m_x]\times[-m_y,m_y]`。圆完全在方格内当且仅当 `\lVert H\rVert\le T`；该圆盘面积为 `\pi T^2`，且完全包含在允许矩形中。

## 详细推导

因此圆完全在方格内的概率为

\[
4\int_{[0,1]^2}\pi T^2\,dC=4\pi\,\mathbb E[T^2]。
\]

对单个均匀坐标，其到最近边距离至少为 `t` 的概率是 `1-2t`，其中 `0\le t\le1/2`。两个坐标独立，故

\[
\Pr(T\ge t)=(1-2t)^2。
\]

由非负随机变量的尾积分恒等式，

\[
\mathbb E[T^2]
=\int_0^{1/2}2t\Pr(T\ge t)\,dt
=\int_0^{1/2}2t(1-2t)^2\,dt
=\frac1{24}。
\]

于是完全包含的概率为

\[
4\pi\cdot\frac1{24}=\frac\pi6。
\]

所求事件是它的补集。

## 算法或计算方法

`solution.py` 实现精确闭式概率，以及检查一条直径所对应圆是否留在单位正方形内的直接几何判定；不采用模拟。

## 时间与空间复杂度

闭式计算和一次包含判定都使用 `O(1)` 时间和空间。

## 程序实现

在仓库根目录执行：

```bash
python3 puzzles/2024/2024-02-some-off-square/solution.py
pytest puzzles/2024/2024-02-some-off-square/test_solution.py
```

程序会输出精确形式和十进制近似值。

## 答案验证

测试覆盖完全包含、退化和越界的直径例子，以及概率补集关系。变量代换证明先于打开官方解答完成；之后独立得到的表达式与官方一致。

## 最终答案

\[
\boxed{1-\frac\pi6}。
\]

## 假设与限制

- 与边界相切视为完全包含；连续抽样下该情形概率为零。
- 使用闭单位正方形；对该概率而言与开方形的解释等价。
- 不复制官方图像或官方解答文字。

## 官方参考链接

[Jane Street：Some Off Square](https://www.janestreet.com/puzzles/some-off-square-index/)
