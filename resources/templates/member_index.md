# [家庭成员姓名] 档案入口清单（Member Index）

> **最后更新时间戳**：[YYYY-MM-DD]  
> **档案目录**：[相对路径，例如 `家庭健康档案库/张三/`]

## 1. 成员一句话概览

- **关系 / 性别 / 年龄**：[如：父亲 / 男 / [年龄] 岁]
- **当前主要矛盾与优先级**：[问题 1（最高优先级）；问题 2；问题 3]

## 2. 关键基线快照

> 只填写已记录的个体数据；每项都附测量日期，不能用推测值替代。

| 指标或状态 | 最近一次记录 | 日期 | 原始资料指针 |
| :--- | :--- | :--- | :--- |
| [关键指标 1] | [数值/描述] | [YYYY-MM-DD] | [相对路径或报告链接] |
| [关键指标 2] | [数值/描述] | [YYYY-MM-DD] | [相对路径或报告链接] |
| [过敏/重要既往史] | [描述] | [YYYY-MM-DD] | [相对路径或记录链接] |

## 3. 现用药 / 补剂清单指针

- 详见：[active_interventions.md](active_interventions.md)
- **最近审计更新时间戳**：[YYYY-MM-DD]
- **需要优先核对的变更**：[药物、补剂、剂量或停用事项]

## 4. 全部档案文件清单

| 文件名 | 相对路径链接 | 最后更新时间戳 | 用途 |
| :--- | :--- | :--- | :--- |
| 成员档案卡 | [family_member_profile.md](family_member_profile.md) | [YYYY-MM-DD] | 身份、既往史、长期基线 |
| 健康时间轴 | [health_timeline_log.md](health_timeline_log.md) | [YYYY-MM-DD] | 检查、症状、报告和事件顺序 |
| 干预与审计表 | [active_interventions.md](active_interventions.md) | [YYYY-MM-DD] | 用药、补剂、饮食、训练和审计 |
| SOAP 随访记录 | [soap_consultation_template.md](soap_consultation_template.md) | [YYYY-MM-DD] | 每次分析与随访的结构化记录 |
| SBAR 医生沟通单 | [sbar_doctor_ticket.md](sbar_doctor_ticket.md) | [YYYY-MM-DD] | 面诊时向医生呈递的摘要 |

## 5. 新会话读取顺序

1. 先读取本 `member_index.md`，确认成员身份、主要矛盾、关键基线和文件位置。
2. 再读取 `family_member_profile.md` 与 `active_interventions.md`，建立当前状态和用药/补剂上下文。
3. 按本次问题需要展开 `health_timeline_log.md`、SOAP 或 SBAR 文件，优先查看最新时间戳。
4. 检查是否有未决问题、待办和近期复查，再开始研究计划和实时取证。
5. 本次结论写回对应模板，并更新本清单的摘要、指针和更新时间戳。

## 6. 未决问题 / 待办 / 下次复查

- **未决问题**：[需要实时检索或向医生确认的问题]
- **待办事项**：[补充资料、预约、复查或档案维护任务]
- **下次复查时间戳**：[YYYY-MM-DD / 待定]
