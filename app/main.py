from fastapi import FastAPI
from fastapi.responses import JSONResponse
from .routers import logs  

# Like @SpringBootApplication
app = FastAPI(
    title="LogIQ Labs - Log Analysis API",
    description="REST API for parsing and analyzing log files",
    version="1.0.0"
)

# Include routers (like @RestController)
app.include_router(logs.router, prefix="/api")

# Health check endpoint (like Actuator)
@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "logiq-api"}

# exception handler (like @ControllerAdvice)
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={"message": f"Internal server error: {str(exc)}"}
    )