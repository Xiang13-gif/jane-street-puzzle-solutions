# Robot Capture-the-Flag — 中文解答

## 基本资料

- 日期：2024-04-01
- 官方题目：https://www.janestreet.com/puzzles/robot-capture-the-flag-index/
- 完成状态：verified
- 验证状态：verified
- 验证方法：独立条件角度优化、闭式积分、二分法、中点求积交叉验证，以及推导后与官方舍入结果一致
- 题目类型：博弈论、几何概率、极小极大优化、微积分
- 难度：advanced
- 程序语言：Python

## 原创题目摘要

单位圆盘内均匀随机隐藏一个点。一个机器人只知道半径；另一个只知道方向，并沿该方向走一个固定距离。二者在不知道对方行动的情况下同时移动。求固定距离机器人最优选择时，第一个机器人的最大获胜概率。本段为原创摘要。

## 关键观察

- 固定 Erin 的径向移动距离 `e` 和旗帜半径 `r`。
- Aaron 没有角度信息，因此他选定的径向长度 `a` 决定其可胜角度所占比例。
- 单位圆盘的半径密度为 `2r`，从而将博弈化为一维极小极大计算。

## 提示

<details><summary>提示一</summary>

推导 Aaron 的获胜角区间时比较距离平方，可以避免平方根。

</details>

<details><summary>提示二</summary>

当 `r>e/2` 时，选择 `a` 使形如 `a/(2r)+B/(2ar)` 的阈值最小。

</details>

## 解题思路

固定 `r,e` 后，Aaron 可以任取固定方向，因为隐藏角均匀；他的距离平方为

\[
a^2+r^2-2ar\cos\theta，
\]

而 Erin 的距离为 `|r-e|`。先对 `a` 优化 Aaron 的获胜角度测度，再对 `r` 积分，最后对 `e` 最小化所得表达式。

## 详细推导

Aaron 获胜当且仅当

\[
\cos\theta>
\frac{a^2+2re-e^2}{2ar}。
\]

若 `r<e/2`，Aaron 留在圆心必胜。否则令 `B=e(2r-e)>0`，阈值为

\[
\frac a{2r}+\frac B{2ar}，
\]

在

\[
a=\sqrt{e(2r-e)}
\]

处最小。因此条件角概率为

\[
p_r(e)=\frac1\pi\arccos\!\left(\frac{\sqrt{e(2r-e)}}r\right)
\quad(r>e/2)。
\]

按半径密度 `2r` 积分并化简，得到

\[
P(e)=\frac{e^2}{8}+\frac1\pi\left[
\arcsin(1-e)+\frac{4e^2}{3}
-\frac{(1+e)\sqrt{e(2-e)}}3
\right]。
\]

唯一内部驻点满足

\[
(32+3\pi)e\sqrt{e(2-e)}=8(2-e)(1+e)，
\]

平方后为

\[
(32+3\pi)^2e^3=64(2-e)(1+e)^2。
\]

相关根为

\[
e\approx0.501306994212753。
\]

代回得到

\[
P(e)\approx0.166186486474009。
\]

## 算法或计算方法

`solution.py` 计算闭式，使用二分法求单调驻点方程的根，并以中点求积独立积分条件公式；不需要随机模拟。

## 时间与空间复杂度

二分法进行 `k` 次迭代时为 `O(k)` 时间、`O(1)` 空间。独立中点核验使用 `n` 个半径小区间，为 `O(n)` 时间、`O(1)` 空间。

## 程序实现

在仓库根目录执行：

```bash
python3 puzzles/2024/2024-04-robot-capture-the-flag/solution.py
pytest puzzles/2024/2024-04-robot-capture-the-flag/test_solution.py
```

预期输出包含：

```text
Aaron win probability: 0.1661864865
```

## 答案验证

测试覆盖条件分段、最佳回应半径、驻点根、最终概率，以及闭式与中点求积的一致性。推导和代码先完成，之后才打开官方解答；与所要求的十位小数一致。

## 最终答案

\[
\boxed{0.1661864865}。
\]

## 假设与限制

- 平局与 `r=e/2` 边界的概率为零；实现使用该处条件概率的极限值。
- Erin 的固定径向距离在隐藏旗帜前优化。
- 不复制官方解答文字。

## 官方参考链接

[Jane Street：Robot Capture-the-Flag](https://www.janestreet.com/puzzles/robot-capture-the-flag-index/)
