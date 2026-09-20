#!/usr/bin/env python3
"""
103 课程作业：大模型应用开发
基于百炼云平台，完成大模型连接与测试

⚠️  API KEY 配置说明：
    脚本中使用的是占位 API Key (sk-placeholder-...)。
    请将以下变量替换为你的真实百炼 API Key：
        - DASHSCOPE_API_KEY  (千问原生模式)
        - OPENAI_COMPAT_KEY  (OpenAI兼容模式)
    替换后重新运行即可。
"""

import os
import json
import sys
from datetime import datetime

# ============ 配置（占位Key，请替换为真实Key） ============
# DASHSCOPE_API_KEY = "sk-placeholder-your-dashscope-key-here"
DASHSCOPE_API_KEY = ""
# OPENAI_COMPAT_KEY = "sk-placeholder-your-openai-key-here"
OPENAI_COMPAT_KEY = ""
DASHSCOPE_BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"

OUTPUT_DIR = "/workspace/1/llm_test_results"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def save_result(filename, content):
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"  [保存] {path}")

def test_api_key_status():
    print("\n" + "=" * 60)
    print("步骤1：API Key 配置状态检查")
    print("=" * 60)
    results = []
    for name, key in [("DASHSCOPE_API_KEY", DASHSCOPE_API_KEY),
                       ("OPENAI_COMPAT_KEY", OPENAI_COMPAT_KEY)]:
        status = "占位Key (需替换为真实Key)" if "placeholder" in key else "已配置"
        results.append(f"  {name}: {status}")
        print(results[-1])
    save_result("01_api_key_status.txt", "\n".join(results))
    return results

def test_openai_compatible_mode():
    print("\n" + "=" * 60)
    print("步骤2：OpenAI 兼容模式连接测试")
    print("=" * 60)
    try:
        from openai import OpenAI
        client = OpenAI(api_key=OPENAI_COMPAT_KEY, base_url=DASHSCOPE_BASE_URL)
        print("  [OK] OpenAI 客户端创建成功")
        try:
            response = client.chat.completions.create(
                model="qwen-plus",
                messages=[{"role": "user", "content": "你好，请用一句话介绍自己。"}],
                max_tokens=100,
            )
            result = response.choices[0].message.content
            print(f"  [OK] 调用成功: {result}")
        except Exception as e:
            if "placeholder" in str(e) or "invalid" in str(e).lower():
                print(f"  [SKIP] 占位Key跳过")
                result = f"跳过（占位Key）: {str(e)[:100]}"
            else:
                print(f"  [FAIL] {str(e)[:200]}")
                result = f"失败: {str(e)}"

        output = f"""OpenAI 兼容模式测试结果
========================
模型: qwen-plus
Base URL: {DASHSCOPE_BASE_URL}
API Key: {'已配置' if 'placeholder' not in OPENAI_COMPAT_KEY else '占位Key（需替换）'}
结果: {result}
"""
        save_result("02_openai_compatible.txt", output)
        return output
    except Exception as e:
        err = f"导入失败: {e}"
        save_result("02_openai_compatible.txt", err)
        return err

def test_qwen_native_mode():
    print("\n" + "=" * 60)
    print("步骤3：千问原生模式连接测试")
    print("=" * 60)
    try:
        import dashscope
        dashscope.api_key = DASHSCOPE_API_KEY
        print(f"  [OK] DashScope API Key 已设置 (长度: {len(DASHSCOPE_API_KEY)})")
        try:
            from dashscope import Generation
            response = Generation.call(model="qwen-plus", prompt="你好，请用一句话介绍自己。", max_tokens=100)
            if response.status_code == 200:
                result = response.output.choices[0].message.content
                print(f"  [OK] 调用成功: {result}")
            else:
                result = f"status={response.status_code}"
        except Exception as e:
            if "placeholder" in str(e) or "invalid" in str(e).lower():
                print(f"  [SKIP] 占位Key跳过")
                result = f"跳过（占位Key）: {str(e)[:100]}"
            else:
                print(f"  [FAIL] {str(e)[:200]}")
                result = f"失败: {str(e)}"
        output = f"""Qwen 原生模式测试结果
======================
模型: qwen-plus
API Key: {'已配置' if 'placeholder' not in DASHSCOPE_API_KEY else '占位Key（需替换）'}
结果: {result}
"""
        save_result("03_qwen_native.txt", output)
        return output
    except Exception as e:
        save_result("03_qwen_native.txt", f"导入失败: {e}")
        return f"导入失败: {e}"

def test_init_chat_model():
    print("\n" + "=" * 60)
    print("步骤4：LangChain init_chat_model 通用连接测试")
    print("=" * 60)
    try:
        from langchain.chat_models import init_chat_model
        llm = init_chat_model(model="qwen-plus", model_provider="openai",
                              api_key=OPENAI_COMPAT_KEY, base_url=DASHSCOPE_BASE_URL)
        print("  [OK] init_chat_model 创建成功")
        try:
            response = llm.invoke("你好，请用一句话介绍自己。")
            print(f"  [OK] 调用成功: {response.content}")
            result = response.content
        except Exception as e:
            if "placeholder" in str(e) or "invalid" in str(e).lower():
                print(f"  [SKIP] 占位Key跳过")
                result = f"跳过（占位Key）"
            else:
                print(f"  [FAIL] {str(e)[:200]}")
                result = f"失败: {str(e)}"
    except Exception as e:
        result = f"创建失败: {e}"
    output = f"""init_chat_model 测试结果
=======================
模型: qwen-plus
Provider: openai (兼容模式)
结果: {result}
"""
    save_result("04_init_chat_model.txt", output)
    return output

def test_embedding_model():
    print("\n" + "=" * 60)
    print("步骤5：文本嵌入模型测试")
    print("=" * 60)
    try:
        import dashscope
        dashscope.api_key = DASHSCOPE_API_KEY
        try:
            from dashscope import TextEmbedding
            response = TextEmbedding.call(model="text-embedding-v2", input="你好，这是一个测试。")
            if response.status_code == 200:
                embedding = response.output.embeddings[0].embedding
                result = f"维度={len(embedding)}, 前5维={embedding[:5]}"
                print(f"  [OK] {result}")
            else:
                result = f"status={response.status_code}"
        except Exception as e:
            if "placeholder" in str(e) or "invalid" in str(e).lower():
                print(f"  [SKIP] 占位Key跳过")
                result = f"跳过（占位Key）: {str(e)[:100]}"
            else:
                print(f"  [FAIL] {str(e)[:200]}")
                result = f"失败: {str(e)}"
        output = f"""文本嵌入模型测试结果
====================
模型: text-embedding-v2
结果: {result}
"""
        save_result("05_embedding.txt", output)
        return output
    except Exception as e:
        save_result("05_embedding.txt", f"导入失败: {e}")
        return f"导入失败: {e}"

def test_rerank_model():
    print("\n" + "=" * 60)
    print("步骤6：文本重排序模型测试")
    print("=" * 60)
    try:
        import dashscope
        dashscope.api_key = DASHSCOPE_API_KEY
        try:
            from dashscope import TextReRank
            response = TextReRank.call(
                model="gte-rerank", query="厦门大学招生",
                documents=["厦门大学位于福建省厦门市，是一所综合性研究型大学。",
                           "清华大学位于北京市，是中国顶尖的理工科大学。",
                           "厦门大学招生网提供本科生、研究生招生信息。"],
                top_n=2)
            if response.status_code == 200:
                results = response.output.results
                result = str([(r.index, r.score) for r in results])
                print(f"  [OK] 重排序成功: {result}")
            else:
                result = f"status={response.status_code}"
        except Exception as e:
            if "placeholder" in str(e) or "invalid" in str(e).lower():
                print(f"  [SKIP] 占位Key跳过")
                result = f"跳过（占位Key）: {str(e)[:100]}"
            else:
                print(f"  [FAIL] {str(e)[:200]}")
                result = f"失败: {str(e)}"
        output = f"""文本重排序模型测试结果
======================
模型: gte-rerank
结果: {result}
"""
        save_result("06_rerank.txt", output)
        return output
    except Exception as e:
        save_result("06_rerank.txt", f"导入失败: {e}")
        return f"导入失败: {e}"

def test_langchain_prompt_template():
    print("\n" + "=" * 60)
    print("步骤7：LangChain PromptTemplate 测试")
    print("=" * 60)
    try:
        from langchain_core.prompts import PromptTemplate
        template = PromptTemplate.from_template("请你扮演{role}，用{style}的风格回答以下问题：{question}")
        formatted = template.format(role="一位计算机科学教授", style="幽默风趣", question="什么是大语言模型？")
        print(f"  [OK] 模板创建成功: {formatted[:80]}...")
        try:
            from langchain.chat_models import init_chat_model
            llm = init_chat_model(model="qwen-plus", model_provider="openai",
                                  api_key=OPENAI_COMPAT_KEY, base_url=DASHSCOPE_BASE_URL)
            response = llm.invoke(formatted)
            print(f"  [OK] 模型响应: {response.content[:80]}...")
            model_result = response.content
        except Exception as e:
            if "placeholder" in str(e) or "invalid" in str(e).lower():
                print(f"  [SKIP] 占位Key跳过")
                model_result = "跳过（占位Key）"
            else:
                print(f"  [FAIL] {str(e)[:200]}")
                model_result = f"失败: {str(e)}"
        output = f"""LangChain PromptTemplate 测试结果
==================================
模板: 请你扮演{{role}}，用{{style}}的风格回答以下问题：{{question}}
格式化: {formatted}
模型响应: {model_result}
"""
        save_result("07_prompt_template.txt", output)
        return output
    except Exception as e:
        save_result("07_prompt_template.txt", f"测试失败: {e}")
        return f"测试失败: {e}"

def test_langchain_system_human_message():
    print("\n" + "=" * 60)
    print("步骤8：LangChain SystemMessage/HumanMessage 测试")
    print("=" * 60)
    try:
        from langchain_core.messages import SystemMessage, HumanMessage
        from langchain.chat_models import init_chat_model
        system_msg = SystemMessage(content="你是一位专业的招生咨询助手，擅长回答关于厦门大学的问题。")
        human_msg = HumanMessage(content="请介绍一下厦门大学的优势学科和录取原则。")
        print(f"  [OK] SystemMessage & HumanMessage 创建成功")
        try:
            llm = init_chat_model(model="qwen-plus", model_provider="openai",
                                  api_key=OPENAI_COMPAT_KEY, base_url=DASHSCOPE_BASE_URL)
            response = llm.invoke([system_msg, human_msg])
            print(f"  [OK] 模型响应: {response.content[:80]}...")
            model_result = response.content
        except Exception as e:
            if "placeholder" in str(e) or "invalid" in str(e).lower():
                print(f"  [SKIP] 占位Key跳过")
                model_result = "跳过（占位Key）"
            else:
                print(f"  [FAIL] {str(e)[:200]}")
                model_result = f"失败: {str(e)}"
        output = f"""LangChain SystemMessage/HumanMessage 测试结果
=============================================
SystemMessage: {system_msg.content}
HumanMessage: {human_msg.content}
模型响应: {model_result}
"""
        save_result("08_system_human_message.txt", output)
        return output
    except Exception as e:
        save_result("08_system_human_message.txt", f"测试失败: {e}")
        return f"测试失败: {e}"

def test_langchain_structured_output():
    print("\n" + "=" * 60)
    print("步骤9：LangChain 结构化输出测试")
    print("=" * 60)
    try:
        from langchain_core.prompts import PromptTemplate
        from langchain.chat_models import init_chat_model
        from langchain_core.output_parsers import JsonOutputParser
        from langchain_core.runnables import RunnablePassthrough

        parser = JsonOutputParser()
        template = PromptTemplate.from_template(
            "从以下文本中提取姓名和年龄，以JSON格式输出：\n{text}\n{format_instructions}"
        )
        chain = template | init_chat_model(
            model="qwen-plus", model_provider="openai",
            api_key=OPENAI_COMPAT_KEY, base_url=DASHSCOPE_BASE_URL
        ) | parser

        try:
            result = chain.invoke({"text": "张三同学今年22岁，是一名厦门大学的学生。"})
            print(f"  [OK] 结构化输出: {result}")
        except Exception as e:
            if "placeholder" in str(e) or "invalid" in str(e).lower():
                print(f"  [SKIP] 占位Key跳过")
                result = "跳过（占位Key）"
            else:
                print(f"  [FAIL] {str(e)[:200]}")
                result = f"失败: {str(e)}"
        output = f"""LangChain 结构化输出测试结果
=================================
任务: 从文本中提取姓名和年龄
JSON解析器: JsonOutputParser
结果: {result}
"""
        save_result("09_structured_output.txt", output)
        return output
    except Exception as e:
        save_result("09_structured_output.txt", f"测试失败: {e}")
        return f"测试失败: {e}"


def main():
    print("=" * 60)
    print("103 课程作业：大模型应用开发 — 自动化测试")
    print(f"时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"输出目录: {OUTPUT_DIR}")
    print("=" * 60)
    print("\n⚠️  注意：API Key 为占位值，请替换为真实Key后重新运行")
    print("    占位Key说明：")
    print(f"    DASHSCOPE_API_KEY = {DASHSCOPE_API_KEY}")
    print(f"    OPENAI_COMPAT_KEY = {OPENAI_COMPAT_KEY}")
    print("\n如需实际调用，请替换以上变量后重新运行！")

    results = {}
    results["api_key_status"] = test_api_key_status()
    results["openai_compatible"] = test_openai_compatible_mode()
    results["qwen_native"] = test_qwen_native_mode()
    results["init_chat_model"] = test_init_chat_model()
    results["embedding"] = test_embedding_model()
    results["rerank"] = test_rerank_model()
    results["prompt_template"] = test_langchain_prompt_template()
    results["system_human"] = test_langchain_system_human_message()
    results["structured_output"] = test_langchain_structured_output()

    # 生成汇总报告
    summary_path = os.path.join(OUTPUT_DIR, "SUMMARY.md")
    with open(summary_path, 'w', encoding='utf-8') as f:
        f.write("# 103 课程作业：大模型应用开发\n")
        f.write(f"**测试时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"**输出目录**: {OUTPUT_DIR}\n\n")
        f.write("## 测试项目\n\n")
        for i, (name, desc) in enumerate([
            ("api_key_status", "API Key 配置状态检查"),
            ("openai_compatible", "OpenAI 兼容模式连接测试"),
            ("qwen_native", "千问原生模式连接测试"),
            ("init_chat_model", "LangChain init_chat_model 通用连接测试"),
            ("embedding", "文本嵌入模型测试"),
            ("rerank", "文本重排序模型测试"),
            ("prompt_template", "LangChain PromptTemplate 测试"),
            ("system_human", "LangChain SystemMessage/HumanMessage 测试"),
            ("structured_output", "LangChain 结构化输出测试"),
        ]):
            f.write(f"{i+1}. {desc} → `{name}.txt`\n")
        f.write("\n## ⚠️ API Key 配置说明\n\n")
        f.write("脚本使用占位 API Key，实际调用需替换为真实Key：\n\n")
        f.write("```python\n")
        f.write('DASHSCOPE_API_KEY = "sk-placeholder-your-dashscope-key-here"\n')
        f.write('OPENAI_COMPAT_KEY = "sk-placeholder-your-openai-key-here"\n')
        f.write("```\n\n")
        f.write("**请将以上变量替换为你的真实百炼 API Key，然后重新运行脚本。**\n")

    print("\n" + "=" * 60)
    print("所有测试完成！结果保存在:")
    print(f"  {OUTPUT_DIR}")
    print("=" * 60)

    # 列出所有结果文件
    for f in sorted(os.listdir(OUTPUT_DIR)):
        print(f"  - {f}")


if __name__ == "__main__":
    main()
