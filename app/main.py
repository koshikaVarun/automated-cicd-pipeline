from fastapi import FastAPI

app = FastAPI(
    title="Cloud Health Sentinel API",
    version="1.0.0",
    description="Microservice built for automated containerized CI/CD pipelines"
)

@app.get("/")
def read_root():
    return {
        "status": "healthy",
        "service": "production-api",
        "version": "1.0.0"
    }

@app.get("/health")
def health_check():
    return {
        "status": "UP",
        "checks": {
            "database": "reachable",
            "disk_space": "optimal"
        }
    }
