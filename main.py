from agents.manager import ManagerAgent

if __name__ == "__main__":
    task = "制定一个提升电商转化率的完整运营方案"

    manager = ManagerAgent()
    results = manager.run(task)

    print("\n\n✅ 最终结果：\n")
    for r in results:
        print(r)
