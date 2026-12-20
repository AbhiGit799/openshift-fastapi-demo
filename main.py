
from fastapi import FastAPI

app = FastAPI(
    title="OpenShift FastAPI Demo",
    description="Our first normal OpenShift Deployment",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to OpenShift FastAPI Demo!"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.get("/employees")
def get_employees():
    return {
        "employees": [
            {"id": 1, "name": "John", "role": "Developer"},
            {"id": 2, "name": "David", "role": "Tester"},
            {"id": 3, "name": "Smith", "role": "Manager"}
        ]
    }
