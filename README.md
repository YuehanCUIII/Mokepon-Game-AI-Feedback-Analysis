# Mokepon游戏 - 玩家文字反馈分析工作台

使用Python、Streamlit、Deep Agents、DeepSeek、Pandas、ReportLab，将玩家问卷中的文字回答提取、分类，并导出报告。

## 功能

- 上传 Excel 问卷（.xlsx / .xlsm）
- 提取 Q6、Q7 具体经历、Q8 具体经历、Q9、Q10 的非空文字回答
- 根据分类规则生成 AI 分类和依据
- 展示回答数量、玩家人数及分类统计柱状图
- 按分类筛选、查看原话
- 下载 PDF 报告和筛选后的 CSV
- 保存已完成的分析，支持中断后继续

## 分类

1. 规则与技能未理解
2. 战斗状态机制未理解
3. 操作引导不明确
4. 功能异常（仅代表疑似异常）
5. 改进建议

无法归入以上类别的回答标记为“未归类”，包括正面体验、
没有具体建议和证据不足的回答。

## 运行环境

Python 3.12。

首次安装：

```bash
python3.12 -m venv .venv312
./.venv312/bin/python -m pip install -r requirements.txt
```

在项目目录中新建 `.env`：

```text
DEEPSEEK_API_KEY=填写自己的API密钥
```

启动：

```bash
./.venv312/bin/python -m streamlit run app.py
```

## 使用方法

1. 上传符合固定问卷列名的 Excel 文件。
2. 点击开始分析。
3. 查看分类统计、原话与 AI 分类依据。
4. 下载 PDF 或 CSV。

问卷问题和列名保持固定，玩家数量和回答内容可以变化。
分析需要网络连接，并产生模型 API 调用费用。

## 主要文件

- app.py：网页、分析流程、结果缓存及报告导出
- classification_rules.txt：分类规则
- translation_source.py：固定问题及中英文文本
- requirements.txt：运行依赖
- batches/：按批次保存输入和分析结果

## 已进行的功能检查

- 52 名玩家、190 条文字回答的完整流程
- 更换为 5 名玩家、19 条回答后更新统计和报告
- 空表提示
- 缺少必需列提示
- 无文字回答提示
- 分析中断后继续
- PDF 和 CSV 导出

---
# Mokepon Game - Player Text Feedback Analysis Workspace

A tool built with Streamlit, Deep Agents, and DeepSeek to extract and classify text responses from player questionnaires and export reports.

## Features

- Upload Excel questionnaires (.xlsx / .xlsm).
- Extract non-empty text responses from Q6, Q7 experience details, Q8 experience details, Q9, and Q10.
- Generate AI classifications and explanations based on predefined classification rules.
- - Display response counts, player counts, and a bar chart of category statistics.
- Filter responses by category and view original player quotes.
- Download PDF reports and filtered CSV files.
- Save completed results and resume interrupted analyses.

## Categories

1. Rules and Skills Not Understood
2. Battle Status Mechanics Not Understood
3. Unclear Interaction Guidance
4. Suspected Malfunction
5. Improvement Suggestions

Responses that do not fit these categories are marked as “Unclassified.” These may include positive experiences, responses without specific suggestions, or responses with insufficient evidence.

## Requirements

Python 3.12.

First-time installation:

```bash
python3.12 -m venv .venv312
./.venv312/bin/python -m pip install -r requirements.txt
```

Create a `.env` file in the project directory:

```text
DEEPSEEK_API_KEY=your_api_key_here
```

Start the application:

```bash
./.venv312/bin/python -m streamlit run app.py
```

## Usage

1. Upload an Excel file with the required questionnaire column names.
2. Click the start analysis button.
3. Review category statistics, original quotes, and AI classification explanations.
4. Download the PDF report or CSV file.

Questionnaire questions and column names must remain unchanged. The number of players and the response content may vary.

Analysis requires an internet connection and incurs model API usage costs.

## Main Files

- `app.py`: Web interface, analysis workflow, result caching, and report export.
- `classification_rules.txt`: Classification rules.
- `translation_source.py`: Fixed questionnaire questions and Chinese–English text.
- `requirements.txt`: Python dependencies.
- `batches/`: Input data and analysis results saved by batch.

## Functional Checks Performed

- Completed the full workflow with 52 players and 190 text responses.
- Verified updated statistics and reports after switching to a file containing 5 players and 19 responses.
- Checked the empty-file warning.
- Checked the missing-required-column warning.
- Checked the warning for files without text responses.
- Tested resuming an interrupted analysis.
- Tested PDF and CSV exports.


