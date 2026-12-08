from fastapi import FastAPI, status
import models
import schemas
import database
from database import engine, SessionLocal, Base
from routers import auth, profiles


app = FastAPI(
    title="Ege SSO Remastered UI",
    version="1.0.0"
)


Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(profiles.router)




@app.get('/', status_code=status.HTTP_200_OK, response_model=dict)
async def status_check() -> dict:
    return {
        'message' : "Ege SSO Remastered server is up! Welcome a board captain",
        'status' : "OK"
    }