from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel

app = FastAPI(title="Simple FastAPI App")

class User(BaseModel):
    name: str
    email: str

@app.get("/hello")
async def hello():
    """Simple hello endpoint"""
    return {"message": "Hello World"}

@app.get("/")
async def root():
    """Root endpoint"""
    return {"app": "Simple FastAPI", "version": "1.0"}

@app.get("/goodbye")
async def goodbye():
    """Simple goodbye endpoint"""
    return {"message": "Goodbye World"}

@app.post("/users")
async def create_user(user: User):
    """Create a new user"""
    return {"message": f"User '{user.name}' created successfully."}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)