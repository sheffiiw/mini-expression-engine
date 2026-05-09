import gradio as gr
import time

from tokenizer import tokenize
from parser import Parser
from evaluator import evaluate
from parallel import parallel_evaluate
from environment import Environment

env = Environment()

# =========================
# CORE FUNCTION
# =========================
def run_expression(expr):
    try:
        tokens = tokenize(expr)
        ast = Parser(tokens).parse()

        # SEQUENTIAL
        start = time.time()
        seq_result = evaluate(ast, env)
        seq_time = time.time() - start

        # PARALLEL
        start = time.time()
        par_result = parallel_evaluate(ast, env)
        par_time = time.time() - start

        speedup = seq_time / par_time if par_time > 0 else 0

        return (
            seq_result,
            f"{seq_time:.6f}s",
            f"{par_time:.6f}s",
            f"{speedup:.2f}x"
        )

    except Exception as e:
        return str(e), "-", "-", "-"


# =========================
# UI DESIGN
# =========================
with gr.Blocks() as app:

    gr.Markdown("""
    # 🧠 Expression Language Engine
    ### Sequential vs Parallel Evaluation Demo
    """)

    with gr.Row():

        with gr.Column():
            input_box = gr.Textbox(
                label="Enter Expression",
                placeholder="Example: (1+2)*(3+4)"
            )

            run_btn = gr.Button(" Run")

            gr.Examples(
                examples=[
                    "2 + 3 * 4",
                    "max(1,2,3,4)",
                    "(1+2)*(3+4)*(5+6)",
                    "max(1+2, 3+4, 5+6)"
                ],
                inputs=input_box
            )

        with gr.Column():
            result = gr.Textbox(label="Result")
            seq_time = gr.Textbox(label="Sequential Time")
            par_time = gr.Textbox(label="Parallel Time")
            speedup = gr.Textbox(label="Speedup")

    run_btn.click(
        fn=run_expression,
        inputs=input_box,
        outputs=[result, seq_time, par_time, speedup]
    )

    gr.Markdown("""
    ---
    ### 📌 Features:
    - AST-based interpreter
    - Variables & functions
    - Sequential evaluation
    - Parallel execution (multiprocessing)
    - Performance comparison
    """)

# =========================
# FIXED LAUNCH (IMPORTANT)
# =========================
if __name__ == "__main__":
    app.launch(server_port=7860)