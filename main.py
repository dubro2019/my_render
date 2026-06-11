from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello from Render! Your python script is running."}

@app.get("/line")
def line_test():
    return {"status": "LINE連携の準備OK！"}