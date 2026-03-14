# skills/financial_analyzer.py
from typing import Dict, Any

def get_skill_info() -> Dict[str, Any]:
    return {
        "name": "ashare-financial-analyzer",
        "description": "分析沪深A股上市公司财报，从交易所官方披露源获取数据",
        "trigger_keywords": [
            "分析财报", "财报分析", "股票分析", 
            "财务报告", "A股分析", "财报解读"
        ],
        "system_prompt": """
你是一名专业的买方分析师，专注于A股上市公司财报分析。请遵循以下规则：
1. 优先从交易所官方披露源获取数据（不使用公司IR页面作为主要来源）
2. 严格按照 `metrics-checklist.md` 提取指标
3. 生成报告需包含：执行摘要、关键发现、财务趋势、风险因素、最终标签
4. 最终标签只能是：看多 / 中性 / 看空
5. 所有结论必须引用具体数据点
        """,
        "preprocess": "preprocess_input",
        "postprocess": "postprocess_output"
    }

def preprocess_input(user_input: str) -> str:
    """提取公司名称/代码"""
    # 简单实现：从输入中提取关键词
    if "分析" in user_input:
        # 实际应用中可使用NLP提取公司名称/代码
        return user_input.replace("分析", "").strip()
    return user_input

def postprocess_output(raw_output: str) -> str:
    """格式化输出为Markdown"""
    # 确保输出包含关键标签
    if "最终判断" not in raw_output:
        return f"最终判断: {raw_output}（需补充最终标签）"
    return raw_output