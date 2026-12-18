
import os
import urllib.request
import urllib.error

from fastapi import FastAPI

app = FastAPI(title="Multi Instance FastAPI")

PORTS = [8001, 8002, 8003, 8004, 8005]


@app.get("/")
def home():
    return {
        "message": "FastAPI server is running successfully"
    }


@app.get("/info")
def instance_info():
    return {
        "message": "FastAPI instance is running",
        "port": os.getenv("APP_PORT", "unknown")
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "FastAPI",
        "port": os.getenv("APP_PORT", "unknown")
    }


@app.get("/status")
def overall_status():
    results = []

    for port in PORTS:
        url = f"http://127.0.0.1:{port}/health"

        try:
            with urllib.request.urlopen(url, timeout=2) as response:
                results.append({
                    "port": port,
                    "status": "healthy"
                })

        except (urllib.error.URLError, TimeoutError):
            results.append({
                "port": port,
                "status": "unavailable"
            })

    healthy_count = sum(
        1 for item in results
        if item["status"] == "healthy"
    )

    return {
        "total_instances": len(PORTS),
        "healthy_instances": healthy_count,
        "overall_status": (
            "healthy" if healthy_count == len(PORTS)
            else "degraded"
        ),
        "instances": results
    }
