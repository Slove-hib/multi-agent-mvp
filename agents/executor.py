from llm import call_llm

class ExecutorAgent:
    def run(self, step, context=""):
        prompt = f"""
你是执行Agent，请完成任务步骤。

步骤：
{step}

上下文：
{context}

输出执行结果：
"""
        return call_llm(prompt)
