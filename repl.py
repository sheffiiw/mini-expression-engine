from tokenizer import tokenize
from parser import Parser
from evaluator import evaluate
from environment import Environment
from benchmark import benchmark

env = Environment()

print("Expression Engine (type exit, bench)")

while True:
    text = input(">>> ")

    if text == "exit":
        break

    if text == "bench":
        expr = input("expr: ")
        tokens = tokenize(expr)
        ast = Parser(tokens).parse()
        benchmark(ast, env)
        continue

    tokens = tokenize(text)
    ast = Parser(tokens).parse()
    result = evaluate(ast, env)

    print(result)