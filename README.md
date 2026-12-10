# 商品期货截面单因子检验

对商品期货动量、基差、展期、期限结构和仓单等因子进行截面排序与分层检验。历史盘点覆盖 **188 个因子定义与参数版本**，其中 **187 个有有效检验**。

[研究报告](report.md) · [因子族统计](results/factor_families.csv) · [代表因子结果](results/representative_rank_ic.csv)

## 代表因子表现

![基差、展期、动量与仓单因子的平均 Rank IC 随标签期限变化](figures/rank_ic_by_horizon.png)

[五分组表现与分年 Rank IC](report.md#代表因子表现) · [各期限指标 CSV](results/factor_performance_by_horizon.csv)

## 运行演示

在 Python 3 环境里运行以下命令。示例即时生成合成期货行情并以 20 日价格动量演示逐日 Rank IC 和五组标签差。

```sh
python -m pip install -r requirements.txt
python examples/synthetic_demo.py
```

历史结果取自研究归档的汇总指标。合成示例用于练习检验流程，使用独立的简单标签与参数。
