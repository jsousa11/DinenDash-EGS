from fastapi import FastAPI
from routes.api import router as api_router
import uvicorn
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="ROute Optimization service",
    version="1.0",
    root_path="/routes"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://grupo8-egs.deti.ua.pt", ".*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(api_router, prefix="/v1")

if __name__ == '__main__':
    uvicorn.run(app, host="0.0.0.0", port=8000)
