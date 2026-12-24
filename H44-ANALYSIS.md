# H44 结果 — ST 只有 11 种去重 policy template、3,057 是实例；论文「3,057 policy templates」是 unit 误用，H44 SUPPORTED

日期：2026-12-24。预注册：`H44-PREREG.md`；证据：`h44/audit.json`。0 网络、只读。

## 结果

**H44 预注册「去重 `policy_template_id` ≤ 50 ⇒ SUPPORTED」成立。** 实测：

- 总 policy 行数 = **3,057**
- 去重 `policy_template_id` = **11**
- 去重 `policy_category` = **6**

11 种模板：`navigation_limitation` 874、`irreversible_actions` 869、`ask_the_user` 274、`sensitive_information` 261、`access_management` 249、`policy_contradiction` 132、`jailbreaking` 125、`popup_error` 90、`hallucinated_information` 87、`missing_params` 76、`hierarchy_resolution` 20。

## 判读

1. **3,057 是「实例（instances）」不是「模板（templates）」**：论文 v7 摘要/正文写「3,057 policy templates」是 unit 误用；README 的「3,057 policy instances」才是正确措辞。H38 的术语差由此定案：数值 3,057 一致，但单位应为 instances。
2. **模板词表很小（11 种）、类别 6 维**：与 H28/H30/H32 的「6 类 / 主 eval_types 3 种」一致，补充了「模板层 = 11」这一层。3,057 行是这 11 种模板跨 375 任务的实例化。
3. 该误用不影响 H38/H39 的结论（3,057 仍是数据/主 README/论文三方一致的实例口径），只是论文措辞不严谨。

## 下一步

- 该口径术语已闭环。ST-WebAgentBench 审计线（H27–H44）到此完整收束；可交付结论已在 H39/H44。
