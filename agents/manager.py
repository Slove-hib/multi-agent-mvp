from agents.planner import PlannerAgent
from agents.executor import ExecutorAgent
from agents.reviewer import ReviewerAgent
from memory import Memory
from config import MAX_RETRY

class ManagerAgent:
    def __init__(self):
        self.planner = PlannerAgent()
        self.executor = ExecutorAgent()
        self.reviewer = ReviewerAgent()
        self.memory = Memory()

    def parse_steps(self, plan):
        return [line.strip() for line in plan.split("\n") if line.strip()]

    def is_pass(self, review):
        return "是" in review

    def run(self, task):
        print("🧠 Planning...\n")
        plan = self.planner.run(task)
        print(plan)

        steps = self.parse_steps(plan)

        final_results = []

        for step in steps:
            retry = 0
            result = None

            while retry <= MAX_RETRY:
                print(f"\n⚙️ 执行: {step} (尝试 {retry+1})")

                context = self.memory.get_all()
                result = self.executor.run(step, context)
                print("结果:", result)

                review = self.reviewer.run(result)
                print("评估:", review)

                if self.is_pass(review):
                    break

                retry += 1

            self.memory.add(result)
            final_results.append({
                "step": step,
                "result": result,
                "review": review
            })

        return final_results
