import uvicorn
from app.main import app

from dotenv import load_dotenv
load_dotenv('.env')

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=80)