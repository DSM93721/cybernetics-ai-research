# H68 预注册 — 分层校准：EWC 的 ECE 优势是准确率带来的吗？（错误预测置信度）

冻结：2026-12-24，H67 后。H67：EWC 的 ECE 0.313→0.019，但 acc_A 也 +0.3715 —— 校准改善可能只是准确率高的副产品。H68 按「正确/错误」分层看置信度：**错误预测上的平均置信度**（过自信指标）EWC 是否显著低于 control。

## 系统与臂

- H61/H67 的 45° 旋转任务（A dirs=`e_k×3`；B dirs=`(e_k+e_{k+1})/√2×3`），单头 5-class，30 种子，300 步，修正 harness。
- 臂：control、damped EWC λ=100、rehearsal。
- 结局（学 B 后，task-A 测试、max softmax 置信度）：
  - `conf_wrong`：错误预测的平均置信度
  - `conf_correct`：正确预测的平均置信度
  - `ECE`（10 bins）

## 判据

- **主判据**：`conf_wrong(control) − conf_wrong(EWC) > 0` 且配对单侧符号置换 p<0.05 ⇒ SUPPORTED（EWC 错时更少过自信，校准优势不是纯准确率）。
- **次级**：conf_correct、ECE 报告；rehearsal 同法报告。

## 限制

- 只此任务对；max-prob 置信度；未做 accuracy 严格匹配的对照。
