import math
from collections import deque
from datetime import datetime
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from asteval import Interpreter

# ---- แก้ไขที่ 1: Import Pydantic models เข้ามา ----
from schemas import ExpressionIn, CalculatorLog

HISTORY_MAX = 1000
history = deque(maxlen=HISTORY_MAX)

app = FastAPI(title="Mini Calculator API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------- Safe evaluator ----------
aeval = Interpreter(minimal=True, usersyms={"pi": math.pi, "e": math.e})


# ---- แก้ไขที่ 2: ปรับปรุงฟังก์ชัน /calculate ----
@app.post("/calculate")
def calculate(data: ExpressionIn):
    original_expr = data.expr
    from dependencies import expand_percent
    try:
        code = expand_percent(data.expr).replace("×", "*").replace("÷", "/")
        result = aeval(code)

        if aeval.error:
            msg = "; ".join(str(e.get_error()) for e in aeval.error)
            aeval.error.clear()
            return {"expr": original_expr, "result": "", "error": msg}

        history.append({
            "timestamp": datetime.now().isoformat(),
            "expr": original_expr,
            "result": result
        })
        return {"expr": original_expr, "result": result, "error": ""}
    except Exception as e:
        return {"expr": original_expr, "error": str(e)}


# ---- แก้ไขที่ 3: ปรับปรุงฟังก์ชัน /history (GET) ----
@app.get("/history")
def get_history() -> list[CalculatorLog]: # <-- เพิ่ม Response Model
    """Get the calculation history."""
    return list(history) # <-- แปลงเป็น list ก่อนส่งกลับ


# ---- ไม่มีการแก้ไข: ฟังก์ชัน /history (DELETE) ยังคงเดิม ----
@app.delete("/history")
def clear_history():
    """Clear the calculation history."""
    history.clear()
    return {"ok": True, "message": "History cleared."}