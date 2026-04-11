<div align="center">

# LLM for Symbolic Regression

[![Awesome](https://img.shields.io/badge/Awesome-0066CC?style=for-the-badge&logo=awesome-lists&logoColor=white)](https://github.com/sindresorhus/awesome)
[![License](https://img.shields.io/badge/License-Apache%202.0-red?style=for-the-badge&logo=apache&logoColor=white)](http://www.apache.org/licenses/LICENSE-2.0)

</div>

## 目录

- [传统的符号回归](#传统的符号回归)
- [大模型增强先验](#大模型增强先验)
- [大模型改进搜索算法](#大模型改进搜索算法)
- [大模型调用外部工具](#大模型调用外部工具)
- [基于大模型的符号回归测试基准](#基于大模型的符号回归测试基准)
- [基于大模型的符号回归的应用](#基于大模型的符号回归的应用)

---

## 传统的符号回归

| 年份 | 会议/期刊 | 论文 | 链接 | 摘要 | 代码 |
| --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - |

---

## 大模型增强先验

| 年份 | 会议/期刊 | 论文 | 链接 | 摘要 | 代码 |
| --- | --- | --- | --- | --- | --- |
| 2026 | AAAI | CoEvo-Continual-Evolution-of-Symbolic-Solutions-Using-Large-Language-Models | [论文](http://arxiv.org/abs/2412.18890) | [笔记](papers/[大模型改进搜索算法｜大模型增强先验]-[AAAI]-[2026]-[CoEvo-Continual-Evolution-of-Symbolic-Solutions-Using-Large-Language-Models].md) | [代码](https://github.com/pgg3/CoEvo) |
| - | - | - | - | - | - |

---

## 大模型改进搜索算法

| 年份 | 会议/期刊 | 论文 | 链接 | 摘要 | 代码 |
| --- | --- | --- | --- | --- | --- |
| 2025 | Arxiv | DrSR-LLM-based-Scientific-Equation-Discovery-with-Dual-Reasoning-from-Data-and-Experience | [论文](https://arxiv.org/abs/2506.04282) | [笔记](papers/[大模型改进搜索算法]-[Arxiv]-[2025]-[DrSR-LLM-based-Scientific-Equation-Discovery-with-Dual-Reasoning-from-Data-and-Experience].md) | [代码](https://github.com/) |
| 2025 | ICLR | LLM-SR-Scientific-Equation-Discovery-via-Programming-with-Large-Language-Models | [论文](https://arxiv.org/abs/2404.18400) | [笔记](papers/[大模型改进搜索算法]-[ICLR]-[2025]-[LLM-SR-Scientific-Equation-Discovery-via-Programming-with-Large-Language-Models].md) | [代码](https://github.com/deep-symbolic-mathematics/LLM-SR) |
| 2026 | AAAI | CoEvo-Continual-Evolution-of-Symbolic-Solutions-Using-Large-Language-Models | [论文](http://arxiv.org/abs/2412.18890) | [笔记](papers/[大模型改进搜索算法｜大模型增强先验]-[AAAI]-[2026]-[CoEvo-Continual-Evolution-of-Symbolic-Solutions-Using-Large-Language-Models].md) | [代码](https://github.com/pgg3/CoEvo) |
| 2024 | NeurIPS | LaSR-Symbolic-Regression-with-a-Learned-Concept-Library | [论文](https://arxiv.org/abs/2409.09359) | [笔记](papers/[大模型改进搜索算法]-[NeurIPS]-[2024]-[LaSR-Symbolic-Regression-with-a-Learned-Concept-Library].md) | [代码](https://github.com/trishullab/LibraryAugmentedSymbolicRegression.jl.git) |
| - | - | - | - | - | - |

---

## 大模型调用外部工具

| 年份 | 会议/期刊 | 论文 | 链接 | 摘要 | 代码 |
| --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - |

---

## 基于大模型的符号回归测试基准

| 年份 | 会议/期刊 | 论文 | 链接 | 摘要 | 代码 |
| --- | --- | --- | --- | --- | --- |
| 2025 | ICML | LLM-SRBench-A-New-Benchmark-for-Scientific-Equation-Discovery-with-Large-Language-Models | [论文](http://arxiv.org/abs/2504.10415) | [笔记](papers/[基于大模型的符号回归测试基准]-[ICML]-[2025]-[LLM-SRBench-A-New-Benchmark-for-Scientific-Equation-Discovery-with-Large-Language-Models].md) | [代码](https://huggingface.co/datasets/nnheui/llm-srbench) |
| - | - | - | - | - | - |

---

## 基于大模型的符号回归的应用

| 年份 | 会议/期刊 | 论文 | 链接 | 摘要 | 代码 |
| --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - |

---

## 仓库结构

```text
review-for-symbolic-regression/
├── image/              # 存放论文相关的图片、图表等
├── paper/              # 论文摘要
├── Example.md          # 论文摘要的撰写范例
└── README.md           # 本说明文件
```

---

## 工具使用

本项目提供 `main.py` 脚本用于自动解析论文文件并更新 README.md 表格。

### 环境要求

```bash
pip install -r requirements.txt
# 或使用 uv
uv sync
```

### 命令行参数

| 参数 | 说明 |
| --- | --- |
| `--all`, `-a` | 扫描 `papers/` 目录，处理所有论文文件 |
| `--paper`, `-p` | 指定单个论文文件路径 |
| `--force`, `-f` | 强制覆盖已存在的论文条目（先删除旧条目再插入新条目） |
| `--check`, `-c` | 仅检查，不写入文件（仅在 `--all` 模式下生效） |
| `--rename`, `-r` | 重命名 `papers/` 目录下所有 `.md` 文件为标准格式 |
| `--dry-run`, `-n` | 预览重命名结果，不实际执行（需配合 `--rename` 使用） |

### 使用示例

```bash
# ========== 论文添加与更新 ==========

# 添加单篇论文（自动跳过已存在的）
uv run main.py --paper "papers/[方向]-[会议]-[年份]-[论文名].md"

# 更新已存在的论文（使用 --force 先删旧再插新）
uv run main.py --paper "papers/[方向]-[会议]-[年份]-[论文名].md" --force

# 扫描并处理 papers/ 目录下所有论文（自动跳过已存在的）
uv run main.py --all

# 检查 papers/ 目录下有哪些论文会被添加（不写入）
uv run main.py --all --check

# 强制重新添加所有论文（会删除旧条目后重新插入，用于更新修改过的论文）
uv run main.py --all --force

# ========== 文件重命名 ==========

# 预览要重命名的文件（不会实际执行）
uv run main.py --rename --dry-run

# 将 papers/ 目录下所有文件重命名为标准格式
# 格式：[方向]-[会议/期刊名]-[年份]-[论文名].md
# 多方向用 ｜ 分隔，如：[方向1｜方向2]-[会议]-[年份]-[论文名].md
uv run main.py --rename

# 强制重命名（包括已是标准格式的文件）
uv run main.py --rename --force
```

### 文件命名规范

文件名格式：`[方向]-[会议/期刊名]-[年份]-[论文名].md`

示例：

- 单方向：`[搜索算法]-[NeurIPS]-[2024]-[LaSR-Symbolic-Regression-with-a-Learned-Concept-Library].md`
- 多方向：`[搜索算法｜增强先验]-[AAAI]-[2026]-[CoEvo-Continual-Evolution-of-Symbolic-Solutions].md`

方向请使用 README.md 表格中的分类，多个方向用 `｜` 分隔。

---

## 如何贡献

我们鼓励所有成员积极贡献自己阅读的论文摘要，请严格遵循以下步骤：

### 1. Fork & Clone

Fork 本仓库到你的 GitHub 账户，然后克隆到本地。

```
git clone https://github.com/你的用户名/review-for-symbolic-regression.git && cd review-for-symbolic-regression
```

### 2. 添加原始仓库为 upstream

```
git remote add upstream https://github.com/你的用户名/review-for-symbolic-regression.git
```

### 3. 每次准备撰写新摘要前，请先同步主分支并创建一个独立分支

a) 切换回主分支并拉取上游最新代码

```
git checkout main
git pull upstream main
```

b) 创建并切换到一个新分支 (分支名建议反映论文内容)

```
git checkout -b 分支名
```

### 4. 命名规范

`paper/` 下的文件名请严格按照以下格式命名：

```
[方向]-[会议/期刊名]-[年份]-[论文名(完整的名字而不是缩写)].md
```

示例: `LLM-S-NeurIPS-2023-Symbolic-Regression-with-LLM.md`

研究方向请参考本 README.md 中的分类，倘若是其中没有的，请手动添加，并在命名时使用新增的方向名称。

论文正文第一行的标题格式同样支持多个方向，写法为 `[方向1｜方向2]-[会议/期刊名]-[年份]-[论文名]`。

`image/` 下的文件命名为 `[年]-[月]-[日]-[编号]-[姓名缩写].png`

示例：`2024010101mmh.png`

### 5. 填写内容

参照 Example.md 中的模板，填写论文的各项信息，确保内容精炼、准确。

### 6. 修改 README.md

参照 README.md 中的表格，增加新论文的链接、摘要和代码。

### 7. 提交、同步与推送

1) 暂存并提交本地更改

```
git add .
git commit -m "你的提交信息，例如：Add summary for [论文名]"
```

2) 推送当前功能分支到你个人的 GitHub (origin)

```
git push origin 分支名
```

### 8. 发起 Pull Request

向本仓库的主分支发起一个 Pull Request (PR)，并等待审核合并。
