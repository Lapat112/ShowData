import os
from contextlib import asynccontextmanager
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from psycopg_pool import ConnectionPool
from fastapi import Request
from fastapi import HTTPException

load_dotenv()
receivedData = None

conninfo = (
    f"host={os.getenv('DB_HOST')} "
    f"port={os.getenv('DB_PORT')} "
    f"dbname={os.getenv('DB_NAME')} "
    f"user={os.getenv('DB_USER')} "
    f"password={os.getenv('DB_PASSWORD')}"
)

pool = ConnectionPool(conninfo, open=False)



@asynccontextmanager
async def lifespan(app: FastAPI):
    pool.open()
    yield
    pool.close()


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)



class User(BaseModel):
    name: str


@app.get("/")
def home():
    return {"message": "this API is running 9501"}






@app.get("/Showdatausers")
async def get_users():
    try:
        with pool.connection() as conn:
            with conn.cursor() as cur:
                cur.execute('SELECT * FROM public."SearchforPersonnel"')
                rows = cur.fetchall()

                columns = [desc[0] for desc in cur.description]

                result = [
                    dict(zip(columns, row))
                    for row in rows
                ]

        return result

    except Exception as error:
        print(error)
        raise HTTPException(
            status_code=500,
            detail="ดึงข้อมูลไม่สำเร็จ"
        )


@app.get("/ShowCv/User")
async def get_cv_user():
    try:
        with pool.connection() as conn:
            with conn.cursor() as cur:
                cur.execute("""SELECT
                        "SearchforPersonnel"."public_id" AS "HeadId",
                        "SearchforPersonnel"."Cvlink",
                        "CV".*
                    FROM public."SearchforPersonnel"
                    JOIN public."CV"
                    ON "SearchforPersonnel"."Cvlink" = "CV"."Id"
                """)

                rows = cur.fetchall()

                columns = [
                    desc[0] for desc in cur.description
                ]

                result = [
                    dict(zip(columns, row))
                    for row in rows
                ]

        return result

    except Exception as error:
        print(error)

        raise HTTPException(
            status_code=500,
            detail="ดึงข้อมูลไม่สำเร็จ"
        )




# ===== เพิ่มใหม่: แปลงมาจาก app.get("/fixCv/User") ของ Node.js =====
@app.get("/fixCv/User")
async def fix_cv_user():
    try:
        with pool.connection() as conn:
            with conn.cursor() as cur:
                cur.execute("""SELECT
                        "SearchforPersonnel".*,
                        "SearchforPersonnel"."Id" AS "HeadId",
                        "SearchforPersonnel"."Cvlink",
                        "CV".*
                    FROM public."SearchforPersonnel"
                    JOIN public."CV"
                    ON "SearchforPersonnel"."Cvlink" = "CV"."Id"
                """)

                rows = cur.fetchall()

                columns = [
                    desc[0] for desc in cur.description
                ]

                result = [
                    dict(zip(columns, row))
                    for row in rows
                ]

        return result

    except Exception as error:
        print(error)

        raise HTTPException(
            status_code=500,
            detail="ดึงข้อมูลไม่สำเร็จ"
        )






if __name__ == "__main__":
   uvicorn.run(app, host="localhost", port=9501)