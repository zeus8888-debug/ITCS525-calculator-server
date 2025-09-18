# ในไฟล์ test_main.py
from fastapi.testclient import TestClient
from main import app # Import ตัวแอป FastAPI ของเราจากไฟล์ main.py

# สร้าง client จำลองขึ้นมาเพื่อใช้เรียก API
client = TestClient(app)

# --- ตัวอย่างโค้ดเทสสำหรับ API /calculate ---
def test_calculate_success():
    """
    ทดสอบ /calculate กรณีที่ทำงานสำเร็จ
    """
    # จำลองการส่ง request ไปที่ POST /calculate
    response = client.post("/calculate", json={"expr": "5 * 2"})
    
    # ตรวจสอบว่า API ตอบกลับมาด้วย status code 200 (OK)
    assert response.status_code == 200
    
    # ตรวจสอบว่าผลลัพธ์ในการคำนวณถูกต้อง
    data = response.json()
    assert "result" in data
    assert data["result"] == 10.0

def test_calculate_with_percent():
    """
    ทดสอบ /calculate กรณีมีเครื่องหมาย %
    """
    response = client.post("/calculate", json={"expr": "50%"})
    assert response.status_code == 200
    assert response.json()["result"] == 0.5
    
# --- ตัวอย่างโค้ดเทสสำหรับ API /history ---
def test_get_history():
    """
    ทดสอบ /history ว่าส่งข้อมูลกลับมาถูกต้อง
    """
    # ล้าง history เก่าก่อน แล้วยิง API ใหม่เพื่อให้มีข้อมูล
    client.delete("/history")
    client.post("/calculate", json={"expr": "1+1"})

    # จำลองการเรียก GET /history
    response = client.get("/history")
    assert response.status_code == 200
    
    # ตรวจสอบว่าข้อมูลที่ได้เป็น list และมีสมาชิก 1 ตัว
    history_data = response.json()
    assert isinstance(history_data, list)
    assert len(history_data) == 1
    assert history_data[0]["expr"] == "1+1"
    assert "timestamp" in history_data[0] # เช็คว่ามี key timestamp