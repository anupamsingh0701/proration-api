# Spec-Driven Development: Proration Bug API

FastAPI HTTP endpoint that calculates subscription upgrade proration charges supporting legacy (`v1`) and corrected (`v2`) specifications.

## Endpoint Specification

### `POST /` (or any endpoint path)

#### Request Body
```json
{
  "old_price": 19,
  "new_price": 59,
  "days_remaining": 8,
  "days_in_actual_month": 30,
  "spec": "v1"
}
```

#### Response Body
```json
{
  "charge": 10.666666666666666
}
```

## Business Logic
- **v1**: `charge = (new_price - old_price) * (days_remaining / 30)`
- **v2**: `charge = (new_price - old_price) * (days_remaining / days_in_actual_month)`

## Running Locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```
