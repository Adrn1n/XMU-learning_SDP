"""基础 RAG 与优化 RAG。

BaseRAG：检索 -> 基于上下文作答（单轮，无对话记忆）。
OptimizedRAG：检索 -> 重排序 -> 多轮对话记忆 -> 基于上下文作答。
"""

from langchain_core.messages import AIMessage, BaseMessage, HumanMessage

from rag3 import chat_models, config, vectorstores


class BaseRAG:
    """基础 RAG：单轮问答，每次只看当前问题检索到的上下文。"""

    def __init__(self, retriever, llm=None):
        """初始化：传入检索器；llm 未提供时使用 RuleBasedLLM 降级。"""
        self.retriever = retriever
        self.llm = llm if llm is not None else chat_models.RuleBasedLLM()

    def ask(self, question: str) -> str:
        """回答问题，返回答案字符串。"""
        docs = vectorstores.retrieve_docs(question, self.retriever)
        context_docs = docs[: config.TOP_K]
        messages = chat_models.build_messages(config.CHAT_SYSTEM_PROMPT, None, question)
        return self.llm.generate(messages, context_docs)


class OptimizedRAG:
    """优化 RAG：在基础 RAG 之上增加重排序和多轮对话机制。"""

    def __init__(self, retriever, reranker, llm=None):
        """初始化：reranker 需实现 rerank(query, documents, top_k) 接口。"""
        self.retriever = retriever
        self.reranker = reranker
        self.llm = llm if llm is not None else chat_models.RuleBasedLLM()

    def ask(
        self, question: str, history: list[BaseMessage] | None = None
    ) -> tuple[str, list[BaseMessage]]:
        """回答问题，并维护多轮对话历史。

        返回 (答案, 更新后的历史消息列表)。
        """
        docs = vectorstores.retrieve_docs(question, self.retriever)
        docs = self.reranker.rerank(question, docs, top_k=config.RERANK_TOP_K)
        context_docs = docs[: config.RERANK_TOP_K]
        messages = chat_models.build_messages(
            config.CHAT_SYSTEM_PROMPT, history, question
        )
        answer = self.llm.generate(messages, context_docs)
        new_history = list(history) if history is not None else []
        new_history.append(HumanMessage(content=question))
        new_history.append(AIMessage(content=answer))
        return answer, new_history
