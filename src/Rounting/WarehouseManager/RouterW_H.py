
from fastapi import APIRouter, HTTPException, Request

RouterW_H = APIRouter(tags=["Product"])



#/Dashbord/totalprice

@RouterW_H.get("/Product")
async def get_product(request: Request):
    conn = None
    cursor = None

    try:
        conn = request.app.state.mysql_pool.get_connection()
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










#/Dashbord/totalprice

@RouterW_H.get("/Dashbord/totalprice")
async def totalprice(request: Request):
    conn = None
    cursor = None

    try:
        conn = request.app.state.mysql_pool.get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            SELECT
                SUM(Remaining * Price) AS totalPrice,
                SUM(Remaining) AS totalRemaining
            FROM product;
        """)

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







#/Dashbord/Profit

@RouterW_H.get("/Dashbord/Profit")
async def get_profit(request: Request):
    conn = None
    cursor = None

    try:
        conn = request.app.state.mysql_pool.get_connection()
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
