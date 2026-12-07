"""Reusable Chinese-English labels for the feedback analysis project."""

# 修改固定翻译后更新版本号
LANGUAGE_CONFIG_VERSION = "1.0"


# ---------- 页面和报告文字 ----------

UI_TEXT = {
    "title": (
        "玩家文字反馈分析工作台",
        "Player Feedback Analysis Workspace",
    ),
    "report_title": (
        "玩家文字反馈分析报告",
        "Player Feedback Analysis Report",
    ),
    "feedback_count": ("反馈条数", "Feedback Entries"),
    "player_count": ("涉及玩家数", "Unique Player IDs"),
    "category_summary": ("分类统计", "Category Summary"),
    "feedback_details": ("反馈明细", "Feedback Details"),
    "filter_category": ("按分类筛选", "Filter by Category"),
    "all": ("全部", "All"),
    "full_feedback": ("查看完整反馈", "Full Feedback"),
    "select_feedback": ("选择反馈编号", "Select Feedback ID"),
    "feedback_id": ("反馈编号", "Feedback ID"),
    "player_id": ("玩家编号", "Player ID"),
    "question_id": ("来源题号", "Question ID"),
    "question": ("原题", "Original Question"),
    "quote": ("玩家原话", "Original Quote"),
    "category": ("最终分类", "Final Category"),
    "reason": ("审核后依据", "Reviewed Reason"),
    "review_status": ("审核状态", "Review Status"),
    "verification": ("待验证事项", "Follow-up Verification"),
    "downloads": ("下载", "Downloads"),
    "download_pdf": ("下载 PDF 报告", "Download PDF Report"),
    "download_csv": ("下载当前明细", "Download Filtered CSV"),
    "no_records": ("暂无反馈记录", "No Feedback Records"),
    "not_recorded": ("未记录", "Not Recorded"),
    "translation_pending": (
        "英文译文待生成或更新",
        "English Translation Pending or Outdated",
    ),
    "simulated_data": ("模拟数据", "Simulated Data"),
}


# ---------- 分类 ----------

CATEGORY_EN = {
    "规则与技能未理解": "Rules and Skills Not Understood",
    "战斗状态机制未理解": "Status Effects Not Understood",
    "操作引导不明确": "Unclear Interaction Guidance",
    "功能异常": "Suspected Malfunction",
    "改进建议": "Improvement Suggestions",
    "未归类": "Unclassified",
}

# 图表使用简短英文；含义与完整分类一致
CATEGORY_SHORT_EN = {
    "规则与技能未理解": "Rules and Skills",
    "战斗状态机制未理解": "Status Effects",
    "操作引导不明确": "Interaction Guidance",
    "功能异常": "Suspected Malfunction",
    "改进建议": "Improvement Suggestions",
    "未归类": "Unclassified",
}

CATEGORIES = list(CATEGORY_EN)


# ---------- 审核状态 ----------

STATUS_EN = {
    "待审核": "Pending Review",
    "已审核通过": "Reviewed",
    "已审核并修改理由": "Reviewed; Reason Revised",
    "已审核并修改分类": "Reviewed; Category Revised",
    "已审核并修改分类和理由": "Reviewed; Category and Reason Revised",
}


# ---------- 固定题目 ----------
# 中文题目应与实际问卷一致；题目改变时需要更新中英对照。

QUESTIONS = {
    "Q6": {
        "zh": "这次体验中，哪个时刻让你印象最深？为什么？",
        "en": (
            "Which moment stood out most during this session, and why?"
        ),
    },
    "Q7": {
        "zh": (
            "有没有某个时刻，你不确定下一步该怎么做？"
            "请描述具体经历。"
        ),
        "en": (
            "Was there a moment when you were unsure what to do next? "
            "Please describe what happened."
        ),
    },
    "Q8": {
        "zh": (
            "有没有某次行动的结果与你预期不同？"
            "请描述具体经历。"
        ),
        "en": (
            "Did any action have a different outcome from what you "
            "expected? Please describe what happened."
        ),
    },
    "Q9": {
        "zh": "游戏过程中，哪些地方让你觉得有趣或有成就感？",
        "en": (
            "What parts of the game did you find enjoyable or rewarding?"
        ),
    },
    "Q10": {
        "zh": "如果只能改进一个地方，你最希望改什么？为什么？",
        "en": (
            "If you could improve just one thing, "
            "what would it be and why?"
        ),
    },
    "Q11": {
        "zh": "还有其他想补充的体验吗？",
        "en": "Is there anything else you would like to add?",
    },
}


# ---------- 通用函数 ----------

def ui(key):
    """返回以一个空格连接的中英文字。"""
    zh, en = UI_TEXT[key]
    return f"{zh} {en}"


def bilingual_category(category, short=False):
    """分类中英对照；不修改原始分类值。"""
    if not category:
        category = "未归类"

    mapping = CATEGORY_SHORT_EN if short else CATEGORY_EN
    english = mapping.get(category)

    if english is None:
        return f"{category} [Translation Pending]"

    return f"{category} {english}"


def bilingual_status(status):
    """审核状态中英对照。"""
    if not status:
        status = "待审核"

    english = STATUS_EN.get(status)

    if english is None:
        return f"{status} [Translation Pending]"

    return f"{status} {english}"


def normalize_question(text):
    """仅统一空白，避免误用已经改变题意的题目译文。"""
    return "".join(str(text or "").split())


def question_english(question_id, actual_question_zh):
    """
    题号及中文题目匹配时，返回固定英文译文。
    未知或已修改的题目返回空字符串，供页面提示待翻译。
    """
    question = QUESTIONS.get(question_id)

    if question is None:
        return ""

    if (
        normalize_question(actual_question_zh)
        != normalize_question(question["zh"])
    ):
        return ""

    return question["en"]


def current_translation(record, field):
    """
    获取动态字段的有效英文译文。

    示例字段：
        reviewed_reason
        reviewed_reason_en
        reviewed_reason_source_zh

    中文被修改后，旧译文自动失效。
    此函数只检查译文是否对应当前原文，不保证翻译质量。
    """
    source = str(record.get(field) or "")
    english = str(record.get(f"{field}_en") or "")
    translated_source = record.get(f"{field}_source_zh")

    if not source or not english:
        return ""

    if translated_source != source:
        return ""

    return english


# ---------- 直接运行时检查配置 ----------

if __name__ == "__main__":
    print("语言配置加载成功")
    print("版本：", LANGUAGE_CONFIG_VERSION)
    print("分类数量：", len(CATEGORY_EN))
    print("题目数量：", len(QUESTIONS))
    print("按钮示例：", ui("download_pdf"))
    print(
        "分类示例：",
        bilingual_category("改进建议"),
    )