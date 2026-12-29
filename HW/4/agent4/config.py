"""第四次作业（大模型应用开发04 作业）配置。

所有可配置参数都定义为全大写常量，集中在这一处，
避免在各模块中写死路径与超参数。
"""

import os
from pathlib import Path

# ---------------------------------------------------------------- 路径配置
BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_FILE = BASE_DIR / "knowledge.txt"
RESULTS_DIR = BASE_DIR / "results"
SCREENSHOT_DIR = BASE_DIR / "screenshots"

# ---------------------------------------------------------------- API Key 环境变量
TAVILY_API_KEY_ENV = "TAVILY_API_KEY"
DASHSCOPE_API_KEY_ENV = "DASHSCOPE_API_KEY"

# ---------------------------------------------------------------- 大模型配置
# DASHSCOPE_MODEL 环境变量可覆盖默认模型（如百炼免费额度模型 deepseek-v4.1-flash）
LLM_MODEL = os.environ.get("DASHSCOPE_MODEL", "deepseek-v4.1-flash")
DASHSCOPE_BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
LLM_API_KEY_ENV = DASHSCOPE_API_KEY_ENV

# ---------------------------------------------------------------- 角色与系统提示
SYSTEM_PROMPT = (
    "你是科研助手。"
    "遇到需要实时信息的问题（如最新数据、当前年份等）时，必须调用搜索工具；"
    "遇到数学计算时，必须调用计算器工具，禁止直接口算或直接计算复杂算式；"
    "普通问题直接回答。"
    "若文档查询工具返回“知识库无相关内容”，你必须直接回复“知识库无相关内容”，不得编造或补充。"
)

# ---------------------------------------------------------------- 工具配置
CALC_TOOL_NAME = "calculator"
NO_CONTENT_REPLY = "知识库无相关内容"
SEARCH_TOOL_NAMES = ("tavily_search_results", "tavily_search_results_json")
DOC_TOOL_NAME = "document_query"

# ---------------------------------------------------------------- 测试问题
PART1_QUERIES = [
    "2026年福建厦门的高校数量有多少？",
    "(124 + 356) * 7.2",
]
PART1_DIRECT_QUERY = "什么是大语言模型？"  # 补充测试：普通问题直接回答（不调用工具）
PART2_TURNS = [
    "RAG的核心流程是什么？",
    "那它和Agent有什么区别？",
    "请查询明朝的兵器。",
]

# ---------------------------------------------------------------- Agent 循环配置
MAX_TOOL_ITERATIONS = 5
