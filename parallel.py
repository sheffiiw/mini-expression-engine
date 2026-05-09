from multiprocessing import Pool
from evaluator import evaluate
from ast_nodes import BinOp

def worker(args):
    node, env = args
    return evaluate(node, env)

def parallel_evaluate(node, env):

    # ONLY parallelize bigger binary trees
    if (
        isinstance(node, BinOp)
        and isinstance(node.left, BinOp)
        and isinstance(node.right, BinOp)
    ):

        with Pool(2) as p:
            left_result, right_result = p.map(
                worker,
                [
                    (node.left, env),
                    (node.right, env)
                ]
            )

        if node.op == "+":
            return left_result + right_result
        elif node.op == "-":
            return left_result - right_result
        elif node.op == "*":
            return left_result * right_result
        elif node.op == "/":
            return left_result / right_result
        elif node.op == "<":
            return left_result < right_result
        elif node.op == ">":
            return left_result > right_result
        elif node.op == "<=":
            return left_result <= right_result
        elif node.op == ">=":
            return left_result >= right_result
        elif node.op == "==":
            return left_result == right_result
        elif node.op == "!=":
            return left_result != right_result
        elif node.op == "and":
            return left_result and right_result
        elif node.op == "or":
            return left_result or right_result

    # small/simple expressions → sequential
    return evaluate(node, env)