from http.client import HTTPException
from fastapi import FastAPI


app = FastAPI(title="Work Order API")

WORK_ORDERS ={
    1001: {"id":1001, "mac_Id":"CONV_01", "issue": "Belt Slipping", "status": "OPEN"},
    1002: {"id":1002, "mac_Id":"PUMP_12", "issue": "Sela Leak", "status": "CLOSED"},
    1003: {"id":1003, "mac_Id":"CONV_07", "issue": "Motor Noise", "status": "OPEN"},
}

@app.get("/")
def health_check():
    return {"status": "ok", "service": "Work Order API"}

@app.get("/work_orders/{work_order_id}/")
def getWorkOrder(work_order_id: int):
    wrk_ord = WORK_ORDERS.get(work_order_id)
    if wrk_ord is None:
        return HTTPException(("status_code"=404, detail="Work order not found"))
    else:
        return wrk_ord
    