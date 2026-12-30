def create_job(connection, job_data):

    cursor = connection.cursor(dictionary=True)

    try:

        query = """
        INSERT INTO jobs
        (
            user_id,
            title,
            department,
            description,
            required_skills,
            experience_required,
            location,
            employment_type,
            status
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            job_data["user_id"],
            job_data["title"],
            job_data.get("department"),
            job_data["description"],
            job_data.get("required_skills"),
            job_data.get("experience_required", 0),
            job_data.get("location"),
            job_data.get("employment_type"),
            job_data.get("status", "draft")
        )

        cursor.execute(query, values)

        job_id = cursor.lastrowid

        connection.commit()

        cursor.execute(
            "SELECT * FROM jobs WHERE id = %s",
            (job_id,)
        )

        return cursor.fetchone()

    except Exception:

        connection.rollback()

        raise

    finally:

        cursor.close()



def get_all_jobs(connection, limit=20, offset=0):

    cursor = connection.cursor(dictionary=True)

    try:

        query = """
        SELECT * FROM jobs
        ORDER BY created_at DESC
        LIMIT %s OFFSET %s
        """

        cursor.execute(query, (limit, offset))

        return cursor.fetchall()

    finally:

        cursor.close()



def get_job_by_id(connection, job_id):

    cursor = connection.cursor(dictionary=True)

    try:

        query = "SELECT * FROM jobs WHERE id = %s"

        cursor.execute(query, (job_id,))

        return cursor.fetchone()

    finally:

        cursor.close()


def update_job(connection, job_id, job_data):

    cursor = connection.cursor(dictionary=True)

    try:

        allowed_fields = [
            "title",
            "department",
            "description",
            "required_skills",
            "experience_required",
            "location",
            "employment_type",
            "status"
        ]

        update_fields = []
        values = []

        for field, value in job_data.items():

            if field in allowed_fields:

                update_fields.append(field + " = %s")

                values.append(value)

        if len(update_fields) == 0:

            return None

        values.append(job_id)

        query = (
            "UPDATE jobs SET "
            + ", ".join(update_fields)
            + " WHERE id = %s"
        )

        cursor.execute(query, tuple(values))

        if cursor.rowcount == 0:

            cursor.execute(
                "SELECT * FROM jobs WHERE id = %s",
                (job_id,)
            )

            return cursor.fetchone()

        connection.commit()

        cursor.execute(
            "SELECT * FROM jobs WHERE id = %s",
            (job_id,)
        )

        return cursor.fetchone()

    except Exception:

        connection.rollback()

        raise

    finally:

        cursor.close()



def delete_job(connection, job_id):

    cursor = connection.cursor()

    try:

        query = "DELETE FROM jobs WHERE id = %s"

        cursor.execute(query, (job_id,))

        if cursor.rowcount == 0:

            return False

        connection.commit()

        return True

    except Exception:

        connection.rollback()

        raise

    finally:

        cursor.close()
