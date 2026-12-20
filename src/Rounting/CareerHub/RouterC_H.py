from fastapi import APIRouter, HTTPException, Request

RouterC_H = APIRouter(tags=["CareerHub"])


# ==============================
# Show Users
# ==============================

@RouterC_H.get("/Showdatausers")
async def get_users(request: Request):
    try:
        pool = request.app.state.pg_pool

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


# ==============================
# Show CV User
# ==============================

@RouterC_H.get("/ShowCv/User")
async def get_cv_user(request: Request):
    try:
        pool = request.app.state.pg_pool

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


# ==============================
# Fix CV User
# ==============================

@RouterC_H.get("/fixCv/User")
async def fix_cv_user(request: Request):
    try:
        pool = request.app.state.pg_pool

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