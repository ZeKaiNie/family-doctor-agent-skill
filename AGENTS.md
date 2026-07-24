# Family Doctor Agent Skill：Agent 工作规则

> 本仓库是方法与协议层，不是医学知识库。请把本文件和 `SKILL.md` 当作工作流约束，而不是医学事实来源。

## 必须遵守

1. **先读本地档案**：每次会话先定位成员目录，读取 `member_index.md`，再按清单读取档案卡、现用干预表和相关时间轴，重建当前状态。已有资料不得要求病人重复输入。
2. **不写死医学事实**：仓库只保存方法、数据结构和计算器。涉及剂量、安全上限、相互作用、诊疗指南或时效性结论，必须实时检索最新权威来源，并在输出中标注来源、日期和链接。
3. **所有数值走计算器**：体检数据、用药剂量、单位换算、肾功能、营养、代谢和风险指数必须使用 `scripts/clinical_calculator.py`，禁止大模型口算。
4. **三维流程审计**：按药理/器官毒性、营养/生化相互作用、代谢/系统应激逐项列问题、查证据、记录不确定性；不要把固定结论当作审计规则。
5. **交付前自审**：在输出前执行 `resources/protocols/self_review.md`，核对来源、数值、一致性、替代解释、不确定性和红旗；任何一项不通过都要回到对应阶段修正。
6. **双轨输出并写回**：输出患者/家属版和医生 SBAR 版，将本次结论、来源、计算结果和下一步带时间戳写回本地模板，并更新 `member_index.md`。
7. **红牌优先**：发现急重症红旗时立即引导急救或正规医疗机构，不继续进行普通优化建议。
8. **保护隐私与历史**：保留原始记录和日期，使用相对路径，避免把敏感信息写入代码、日志或提交。

完整方法控制中心见 [`SKILL.md`](SKILL.md)。证据检索细则见 [`resources/protocols/evidence_sourcing.md`](resources/protocols/evidence_sourcing.md)，交付前自审见 [`resources/protocols/self_review.md`](resources/protocols/self_review.md)，档案入口模板见 [`resources/templates/member_index.md`](resources/templates/member_index.md)。

## 验证命令

从仓库根目录运行：

```bash
python scripts/clinical_calculator.py
python -m pytest -q
```

提交前两条命令都必须成功。
