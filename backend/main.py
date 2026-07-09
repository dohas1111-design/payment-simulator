import fastapi

app = fastapi.FastAPI()

@app.get("/")
def root():
    return {"message": "Payment Simulator API is running."}