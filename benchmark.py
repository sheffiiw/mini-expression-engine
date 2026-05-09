import time
from evaluator import evaluate
from parallel import parallel_evaluate

def benchmark(ast, env):

    # --- SEQUENTIAL ---
    env1 = env
    start = time.time()
    result1 = evaluate(ast, env1)
    t1 = time.time() - start

    # --- PARALLEL ---
    env2 = env
    start = time.time()
    result2 = parallel_evaluate(ast, env2)
    t2 = time.time() - start

    print("\n===== BENCHMARK RESULT =====")
    print("Expression Result:", result1)
    print("----------------------------")
    print("Sequential Time:", t1)
    print("Parallel Time:", t2)
    print("Speedup:", t1 / t2 if t2 > 0 else "inf")
    print("============================\n")

    return result1