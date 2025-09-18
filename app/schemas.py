from pydantic import BaseModel

class BaseExpression(BaseModel):
    expr: str
class ExpressionIn(BaseExpression):
    pass
from pydantic import BaseModel
from typing import Union
from datetime import datetime

class BaseExpression(BaseModel):
    expr: str

class ExpressionIn(BaseExpression):
    pass

class ExpressionOut(BaseExpression):
    result: Union[float, str]
    timestamp: str  # หรือ datetime

class CalculatorLog(ExpressionOut):
    pass