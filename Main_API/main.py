from fastapi import FastAPI
import uvicorn


app = FastAPI(title="Main API", 
              description="", 
              version="0.0.2")










if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)





