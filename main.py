from fastapi import FastAPI
import uvicorn

app = FastAPI(title="AI in Energy API")

@app.get("/")
def home():
    return {"message": "Welcome to AI in Energy!"}

@app.get("/calculate/max_demand")
def get_max_demand():
    return {"max_demand_kw": 15.7, "request_id": "abc123", "processing_time_ms": 12.5}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)