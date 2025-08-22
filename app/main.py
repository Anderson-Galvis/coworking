from fastapi import FastAPI
# from app.auth.controller import router as auth_router
from app.routes.Users.UserRoutes import router as UserRoutes

app = FastAPI()

# app.include_router(auth_router, prefix="/api/auth")
app.include_router(UserRoutes, prefix="/api/users", tags=["Users"])

@app.get("/")
def health_check():
    return {"status": "usted es una LOCA"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=False)
