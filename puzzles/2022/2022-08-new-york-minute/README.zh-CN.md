# New York Minute — 中文解答

## 基本资料

- 日期：2022-08-01
- 官方题目：https://www.janestreet.com/puzzles/new-york-minute-index/
- 完成状态：verified
- 验证状态：verified
- 验证方法：确定性单词搜索重建、唯一位置检查、答案提取，以及在独立推导完成后与官方最终地点核对
- 题目类型：单词搜索、国际单位制词头、替换密码、剩余字母提取
- 难度：advanced
- 程序语言：Python

## 原创题目摘要

题目给出一个由异常文本组成的方阵，要求完成一组纽约事务，并找出最后的
会合地点。各个词条像普通单词搜索一样沿直线出现，但搜索前必须先对字母
进行变换；每项有效事务至少有四个字母。本摘要有意省略官方的完整指令与
图片。

## 关键观察

希腊字母 `μ` 是国际单位制（SI）词头 micro（微）的符号。结合标题对“小”
的暗示，可以把它与其他单字母词头按数量级排列：

```text
d, c, m, μ, n, p, f, a, z, y
```

它们依次代表 deci、centi、milli、micro、nano、pico、femto、atto、
zepto、yocto。将每个小写词头符号向更小的量级移动一格，得到

```text
d→c, c→m, m→μ, μ→n, n→p, p→f, f→a, a→z, z→y。
```

其他字符保持不变。这解释了方阵中普通字母与 `μ` 的异常混合。大写 `Y`
与小写 `y` 不同，不参加这项变换。

## 提示

<details><summary>提示一</summary>

把 `μ` 看作单位词头符号，并将它和其他单字母公制词头排成有序序列。

</details>

<details><summary>提示二</summary>

先猜一个可能的纽约地点，把其中每个小写词头符号向更小单位移动一格，再
沿八个直线方向搜索变换后的字符串。

</details>

<details><summary>提示三</summary>

划去所有有效词条后，利用“至少四个字母”的规则辨认一个还应划去的短词。

</details>

## 解题思路

先推断词头替换规则，再提出可能的纽约地点或事务，并对名称编码。只有当
编码结果在八个单词搜索方向中恰好出现一次时，才接受该候选。划去由此得到
的 23 个词条后，按逐行顺序会剩下 13 个格子。其中两个格子属于一个三字母
的 `BUS`，它被最短长度规则排除。删去这两个格子并执行逆替换，即可得到
最终地点。

## 详细推导

记上述单步替换为 \(E\)。编码前先删除空格并转成小写，再应用 \(E\)。例如：

```text
centralpark → meptrzlfzrk
bronxzoo    → bropxyoo
```

通常写作 “New Museum” 的地点在题中用 `newμseum` 表示：`μ` 作为一个
rebus（字形谜），读作 “mu”，代替 “museum” 开头的音节。因此它被编码为
`pewnseuμ`。

在 15×15 的文字转录方阵中搜索，以下 23 项重建事务各自恰好只有一个位置：

| 词条 | 方阵中的编码文本 |
|---|---|
| Bronx Zoo | `bropxyoo` |
| Brooklyn Bridge | `brooklypbricge` |
| Central Park | `meptrzlfzrk` |
| Chinatown | `mhipztowp` |
| Cloisters | `mloisters` |
| Coney Island | `mopeyislzpc` |
| Duane Reade | `cuzperezce` |
| Grand Central | `grzpcmeptrzl` |
| High Line | `highlipe` |
| Holland Tunnel | `hollzpctuppel` |
| Koreatown | `koreztowp` |
| La Guardia | `lzguzrciz` |
| Lincoln Center | `lipmolpmepter` |
| Madison Square | `μzcisopsquzre` |
| New Museum（`newμseum`） | `pewnseuμ` |
| Radio City | `rzciomity` |
| Statue of Liberty | `stztueoaliberty` |
| Stone Street | `stopestreet` |
| subway | `subwzy` |
| taxi | `tzxi` |
| Wall Street | `wzllstreet` |
| Yankee Stadium | `yzpkeestzciuμ` |
| Zabars | `yzbzrs` |

这些词条的格子并集覆盖 225 格中的 212 格。对其余 13 格按从上到下、从左
到右读取，再执行词头逆替换，得到

```text
L I T T L E U I S T A L Y
```

多出的 `U` 与 `S` 位于对角线单词 `BUS` 上；该词的 `B` 已被
`BRONX ZOO` 覆盖。方阵里还有另一个 `BUS`，但它完全包含在已经划去的
`SUBWAY` 中。题目明确规定每项事务至少有四个字母，所以应把前一个三字母
干扰词一并划去。删除它贡献的 `U`、`S` 后，剩下

```text
L I T T L E I T A L Y
```

因此会合地点是唯一确定的。

## 算法或计算方法

`solution.py` 只保存方阵的文字转录，不包含官方图片。程序执行以下步骤：

1. 实现词头替换表及其逆映射；
2. 从每个起点沿八个方向搜索；
3. 要求 23 项重建事务各自恰好只有一个位置；
4. 合并全部已占用格子；
5. 分别尝试方阵中的两个 `BUS`；
6. 只接受其剩余字符逆变换后等于 `littleitaly` 的唯一删除方式。

## 时间与空间复杂度

若方阵有 \(R\) 行、\(C\) 列，词条长度分别为
\(L_1,\ldots,L_k\)，直接搜索的时间复杂度为
\(O(RC\sum_i L_i)\)，辅助空间复杂度为
\(O(\max_i L_i+RC)\)，其中包括已覆盖格子的集合。本题
\(R=C=15\)，\(k=23\)。

## 程序实现

在仓库根目录运行：

```bash
python3 puzzles/2022/2022-08-new-york-minute/solution.py
pytest puzzles/2022/2022-08-new-york-minute/test_solution.py
```

程序会输出每项事务、编码形式和起止坐标，最后输出
`answer = Little Italy`。

## 答案验证

本解答使用四种相互补充的方式检查：

1. 23 个编码词条均只有一个直线位置；
2. 它们占用的格子恰好留下预期的 13 格；
3. 两个 `BUS` 中只有一个能消去多余字符并得到 `littleitaly`；
4. 完成上述独立重建后，再与 Jane Street 公布的最终地点核对，结果一致。

自动化测试覆盖替换规则、位置唯一性、两个 `BUS` 以及最终答案提取。

## 最终答案

最终会合地点是 **Little Italy（小意大利）**。

## 假设与限制

- 方阵坐标和事务列表来自对官方题图的文字重建；本仓库不收录该图片。
- 搜索时不区分大小写，但执行逆替换时会保留刻意出现的大写 `Y`。
- `newμseum` 被解释为 “New Museum” 的字形谜。
- 仅在独立推导完成后，才查阅官方最终答案进行核对。

## 官方参考链接

[Jane Street：New York Minute](https://www.janestreet.com/puzzles/new-york-minute-index/)
