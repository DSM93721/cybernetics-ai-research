# H69 结果 — OOD 检测：EWC 的置信度 AUROC 0.690→0.831，H69 SUPPORTED

日期：2026-12-24。预注册：`H69-PREREG.md`；脚本：`h69/intervene.py`；结果：`h69/result.json`。45° 旋转任务，30 种子，修正 harness；分数 = max-softmax 置信度，AUROC（ID=正类）。

## 结果

| 臂 | AUROC（OOD1：N(0,I)） | AUROC（OOD2：e_5..e_9×3 未用方向） |
|---|---|---|
| control | 0.6904 | 0.6790 |
| damped EWC λ=100 | **0.8313** | **0.8284** |
| rehearsal | 0.7862 | 0.7801 |

配对差（30 种子）：
- EWC−ctrl（OOD1）：**+0.1408**，30/30 正，p<0.00005
- EWC−ctrl（OOD2）：**+0.1494**，30/30 正，p<0.00005
- rehearsal−ctrl（OOD1）：+0.0958，30/30

## 判定

**H69 SUPPORTED**：主判据 AUROC_EWC − AUROC_control = +0.1408（OOD1，30/30、p<0.00005）；次级 OOD2 同向 +0.1494。

## 判读

- EWC 的置信度**更能识别 OOD**：两种 OOD（随机高斯、未用方向）AUROC 都从 ~0.69 升到 ~0.83。
- 与 H68 一致：EWC 的置信度更「有意义」（错时更低、对时更高、OOD 也更容易被判低）。
- rehearsal 同向但弱（0.786 / 0.780）。

## 限制

- OOD 只有两种合成分布；AUROC 只测排序；ID 的 accuracy 不同（未做 accuracy-matched）。

## 下一步

- H70 若续：accuracy-matched 的 OOD AUROC（如比较同 accuracy 水平的控制 seed），或换 OOD 类型（噪声扰动、混合比例）。
