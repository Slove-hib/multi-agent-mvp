from llm import call_llm

class ReviewerAgent:
    def run(self, result):
        prompt = f"""
你是评估专家，请判断结果质量。

结果：
{result}

输出格式：
合格: 是/否
原因: xxx
优化建议: xxx
"""
        return call_llm(prompt)
