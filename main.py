from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Proration API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def calculate_proration(data: dict) -> float:
    if "old_price" not in data or "new_price" not in data or "days_remaining" not in data or "spec" not in data:
        raise ValueError("Missing required fields")

    old_price = float(data["old_price"])
    new_price = float(data["new_price"])
    days_remaining = float(data["days_remaining"])
    spec = str(data["spec"]).strip().lower()

    if spec == "v1":
        divisor = 30.0
    elif spec == "v2":
        if "days_in_actual_month" not in data or data["days_in_actual_month"] is None:
            raise ValueError("days_in_actual_month is required for spec v2")
        divisor = float(data["days_in_actual_month"])
        if divisor == 0:
            raise ValueError("days_in_actual_month cannot be zero")
    else:
        raise ValueError(f"Unknown spec version: {spec}")

    charge = (new_price - old_price) * (days_remaining / divisor)
    return charge

@app.get("/")
@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "proration-api"}

@app.api_route("/{path:path}", methods=["POST"])
async def handle_post(request: Request):
    try:
        body = await request.json()
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid JSON payload")

    try:
        charge = calculate_proration(body)
        return {"charge": charge}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
