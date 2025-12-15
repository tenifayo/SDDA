import io, contextlib, traceback
import re, base64
import matplotlib.pyplot as plt


def code_executor(state):
    """
    Executes generated Python code safely and captures output or errors.
    """

    code = state.get("code")

    if isinstance(code, dict) and "code" in code:
        code = code["code"]

    # Remove ```python fences if present
    code = re.sub(r"^```(?:python)?", "", code.strip(), flags=re.MULTILINE)
    code = re.sub(r"```$", "", code.strip(), flags=re.MULTILINE)

    output_buffer = io.StringIO()
    img_data = None

    try:
        with contextlib.redirect_stdout(output_buffer):
            exec_globals = {"plt": plt}
            exec(code.strip(), exec_globals)

            # Check for any active plot figure
            if plt.get_fignums():
                fig = plt.gcf()
                buf = io.BytesIO()
                fig.savefig(buf, format="png", bbox_inches="tight")
                buf.seek(0)
                img_data = base64.b64encode(buf.getvalue()).decode("utf-8")
                plt.close(fig)

        return {
            "output": output_buffer.getvalue(),
            "image": img_data,
            "error": None,
            "code": code,
        }

    except Exception:
        return {
            "output": None,
            "image": None,
            "error": traceback.format_exc(),
            "code": code,
        }



