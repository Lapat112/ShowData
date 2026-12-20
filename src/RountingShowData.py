import os
from contextlib import asynccontextmanager

import uvicorn
from mysql.connector import pooling
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from psycopg_pool import ConnectionPool

from Rounting.WarehouseManager.RouterW_H import RouterW_H as warehouse_router
from Rounting.CareerHub.RouterC_H import RouterC_H as careerhub_router


load_dotenv()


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


# ==============================
# Shared Connection Pool
# ==============================

app.state.mysql_pool = mysql_pool
app.state.pg_pool = pool


# ==============================
# Middleware
# ==============================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)




@app.get("/")
def home():
    return {"message": "this API is running 9501"}


# ==============================
# Include Router
# ==============================

app.include_router(warehouse_router)
app.include_router(careerhub_router)








if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=9501)