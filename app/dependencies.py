import re
from collections import deque

HISTORY_MAX = 100  # กำหนดค่าตามที่ใช้ในโปรเจกต์

history = deque(maxlen=HISTORY_MAX)

def get_history():
	return history
def expand_percent(expr: str) -> str:
	"""
	สำหรับแปลงสัญลักษณ์ % ในนิพจน์ให้เป็น '/100'
	ตัวอย่าง: '50%' จะกลายเป็น '50/100'
	"""
	# แปลงนิพจน์ที่มี % ให้เป็นรูปแบบที่เทสต้องการ
	# เช่น 5 + 10% -> 5 + ((10/100)*5)
	#      100%   -> (100/100)
	def repl(match):
		a = match.group(1)
		op = match.group(2)
		b = match.group(3)
		return f"{a} {op} (({b}/100)*{a})"

	expr = re.sub(r'(\d+(?:\.\d+)?)\s*([+\-])\s*(\d+(?:\.\d+)?)%', repl, expr)

	# กรณี A * B% หรือ A / B%
	expr = re.sub(r'(\d+(?:\.\d+)?)\s*([*/])\s*(\d+(?:\.\d+)?)%', lambda m: f"{m.group(1)} {m.group(2)} ({m.group(3)}/100)", expr)

	# กรณี standalone เช่น 100%
	expr = re.sub(r'(\d+(?:\.\d+)?)%', lambda m: f"({m.group(1)}/100)", expr)

	return expr
