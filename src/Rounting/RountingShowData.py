import os
from contextlib import asynccontextmanager
import uvicorn
import mysql.connector
from mysql.connector import pooling
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from psycopg_pool import ConnectionPool


load_dotenv()

receivedData = None


# ==============================
# PostgreSQL Connection
# ==============================

conninfo = (
    f"host={os.getenv('DB_HOST')} "
    f"port={os.getenv('DB_PORT')} "
    f"dbname={os.getenv('DB_NAME')} "
    f"user={os.getenv('DB_USER')} "
    f"password={os.getenv('DB_PASSWORD')}"
)

pool = ConnectionPool(conninfo, open=False)


# ==============================
# MySQL Connection Pool
# ==============================

mysql_pool = pooling.MySQLConnectionPool(
    pool_name="warehouse_pool",
    pool_size=5,
    host=os.getenv("MYSQL_HOST"),
    port=int(os.getenv("MYSQL_PORT", 3306)),
    user=os.getenv("MYSQL_USER"),
    password=os.getenv("MYSQL_PASSWORD"),
    database=os.getenv("MYSQL_DATABASE")
)


# ==============================
# Lifespan
# ==============================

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


# ==============================
# CareerHub
# ==============================

@app.get("/Showdatausers")
async def get_users():
    try:
        with pool.connection() as conn:
            with conn.cursor() as cur:

                cur.execute(
                    'SELECT * FROM public."SearchforPersonnel"'
                )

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


@app.get("/ShowCv/User")
async def get_cv_user():
    try:
        with pool.connection() as conn:
            with conn.cursor() as cur:

                cur.execute("""
                    SELECT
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


@app.get("/fixCv/User")
async def fix_cv_user():
    try:
        with pool.connection() as conn:
            with conn.cursor() as cur:

                cur.execute("""
                    SELECT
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


# ==============================
# CareerHub END
# ==============================








# ==============================
# WarehouseManager (MySQL)
# ==============================


@app.get("/Dashbord/totalprice")
async def totalprice():
    conn = None
    cursor = None

    try:
        conn = mysql_pool.get_connection()

        cursor = conn.cursor(dictionary=True)

        cursor.execute(""" SELECT SUM(Remaining * Price) AS totalPrice,SUM(Remaining) AS totalRemaining FROM product; """)

        rows = cursor.fetchone()

        return rows

    except Exception as error:
        print(error)

        raise HTTPException(
            status_code=500,
            detail="เกิดข้อผิดพลาดในการดึงข้อมูล"
        )

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()



@app.get("/Dashbord/Profit")
async def get_profit():
    conn = None
    cursor = None

    try:
        conn = mysql_pool.get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            SELECT *
            FROM selltrace;
        """)

        rows = cursor.fetchall()

        return rows

    except Exception as error:
        print(error)

        raise HTTPException(
            status_code=500,
            detail="เกิดข้อผิดพลาด"
        )

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()



@app.get("/Product")
async def get_product():
    conn = None
    cursor = None

    try:
        conn = mysql_pool.get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            SELECT *
            FROM product;
        """)

        rows = cursor.fetchall()

        return rows

    except Exception as error:
        print(error)

        raise HTTPException(
            status_code=500,
            detail="พัง"
        )

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()


@app.get("/Dashbord/Profit")
async def get_profit():
    conn = None
    cursor = None
    try:
        conn = mysql_pool.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT *
            FROM selltrace;
        """)
        rows = cursor.fetchall()
        return rows
    except Exception as error:
        print(error)
        raise HTTPException(status_code=500, detail="เกิดข้อผิดพลาด")
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()












# ==============================
# WarehouseManager END
# ==============================


if __name__ == "__main__":uvicorn.run(app, host="localhost",port=9501)
