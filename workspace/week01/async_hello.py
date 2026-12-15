"""W1 Day1 异步手感练习（仅标准库，python3 直接运行）。

先读代码预测输出顺序，再运行验证。
AI 应用大量依赖 async/await：LLM API 调用本质是网络 IO 等待，
异步能让单进程同时挂起几十个请求，这是后面 FastAPI 和 Agent 并发的基础。
"""

import asyncio
import time


async def fetch(name: str, delay: float) -> str:
    print(f"start  {name}")
    await asyncio.sleep(delay)  # 模拟一次网络请求等待
    print(f"finish {name} ({delay}s)")
    return name.upper()


async def main() -> None:
    start = time.perf_counter()

    # 并发：三个协程同时挂起等待，总耗时≈最慢的一个(0.5s)，不是之和(1.0s)
    results = await asyncio.gather(
        fetch("A", 0.3),
        fetch("B", 0.5),
        fetch("C", 0.2),
    )

    elapsed = time.perf_counter() - start
    print(f"results={results}  总耗时={elapsed:.2f}s")


if __name__ == "__main__":
    asyncio.run(main())
