from llm import call_llm

class PlannerAgent:
    def run(self, task):
        prompt = f"""
你是任务拆解专家，请将任务拆成可执行步骤。

任务：
{task}

要求：
- 步骤清晰
- 最多5步
- 用编号列表输出
"""
        return call_llm(prompt)
