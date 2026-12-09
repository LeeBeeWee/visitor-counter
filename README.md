# Visitor Counter · 展馆参观人数汇总

课堂样例版本 **v1.1.0**。将一天各团的人数相加，用于核对场馆日报。需要 Python 3.8 或更新版本，无第三方依赖。

| 文件 | 用途 |
| --- | --- |
| [src/count_visits.py](src/count_visits.py) | 统计程序入口 |
| [examples/saturday.txt](examples/saturday.txt) | 三个参观团的人数样例 |

## 快速开始

```text
python src/count_visits.py examples/saturday.txt
```

输出应为 `groups=3 visitors=25`，表示三个团一共 25 人。输入使用 UTF-8 文本，每条记录是一个非负整数，占一行；本版跳过空行。要分析另一份数据，把最后一个参数替换成你自己文件的路径。
