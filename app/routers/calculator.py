from fastapi import APIRouter, Depends
from app.dependencies import expand_percent, get_history
from app.schemas import ExpressionIn, CalculatorLog
from datetime import datetime

router = APIRouter()

@router.post("/calculate", response_model=CalculatorLog)
def calculate(expr_in: ExpressionIn, history=Depends(get_history)):
    expr = expand_percent(expr_in.expr)
    try:
        result = eval(expr)  # ระวังความปลอดภัย! eval ใช้เฉพาะกรณีที่ควบคุม input ได้
    except Exception as e:
        result = str(e)
    log = CalculatorLog(
        timestamp=datetime.now().isoformat(),
        expr=expr_in.expr,
        result=result
    )
    history.append(log)
    return log
