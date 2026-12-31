def get_application_by_id(connection, application_id):

    cursor = connection.cursor(dictionary=True)

    try:
        query = """
        SELECT
            a.id,
            a.candidate_id,
            a.job_id,
            a.status,
            a.applied_at,
            a.updated_at,
            c.full_name AS candidate_name,
            c.email AS candidate_email,
            j.title AS job_title

        FROM applications a

        JOIN candidates c
            ON a.candidate_id = c.id

        JOIN jobs j
            ON a.job_id = j.id

        WHERE a.id = %s
        """

        cursor.execute(query, (application_id,))

        return cursor.fetchone()

    finally:
        cursor.close()


def create_application(connection, application_data):

    cursor = connection.cursor(dictionary=True)

    try:
        query = """
        INSERT INTO applications
        (
            candidate_id,
            job_id,
            status
        )
        VALUES (%s, %s, %s)
        """

        values = (
            application_data["candidate_id"],
            application_data["job_id"],
            "applied"
        )

        cursor.execute(query, values)

        application_id = cursor.lastrowid

        connection.commit()

        
        query = """
        SELECT
            a.id,
            a.candidate_id,
            a.job_id,
            a.status,
            a.applied_at,
            a.updated_at,
            c.full_name AS candidate_name,
            c.email AS candidate_email,
            j.title AS job_title

        FROM applications a

        JOIN candidates c
            ON a.candidate_id = c.id

        JOIN jobs j
            ON a.job_id = j.id

        WHERE a.id = %s
        """

        cursor.execute(query, (application_id,))

        return cursor.fetchone()

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()


def get_all_applications(
    connection,
    limit=20,
    offset=0,
    candidate_id=None,
    job_id=None,
    status=None
):

    cursor = connection.cursor(dictionary=True)

    try:
        query = """
        SELECT
            a.id,
            a.candidate_id,
            a.job_id,
            a.status,
            a.applied_at,
            a.updated_at,
            c.full_name AS candidate_name,
            c.email AS candidate_email,
            j.title AS job_title

        FROM applications a

        JOIN candidates c
            ON a.candidate_id = c.id

        JOIN jobs j
            ON a.job_id = j.id

        WHERE 1=1
        """

        values = []


        if candidate_id is not None:
            query += " AND a.candidate_id = %s"
            values.append(candidate_id)

        if job_id is not None:
            query += " AND a.job_id = %s"
            values.append(job_id)

        if status is not None:
            query += " AND a.status = %s"
            values.append(status)

        query += " ORDER BY a.applied_at DESC LIMIT %s OFFSET %s"

        values.extend([limit, offset])

        cursor.execute(query, tuple(values))

        return cursor.fetchall()

    finally:
        cursor.close()


def update_application_status(connection, application_id, status):

    cursor = connection.cursor(dictionary=True)

    try:
        query = """
        UPDATE applications
        SET status = %s
        WHERE id = %s
        """

        cursor.execute(query, (status, application_id))

        connection.commit()

        
        query = """
        SELECT
            a.id,
            a.candidate_id,
            a.job_id,
            a.status,
            a.applied_at,
            a.updated_at,
            c.full_name AS candidate_name,
            c.email AS candidate_email,
            j.title AS job_title

        FROM applications a

        JOIN candidates c
            ON a.candidate_id = c.id

        JOIN jobs j
            ON a.job_id = j.id

        WHERE a.id = %s
        """

        cursor.execute(query, (application_id,))

        return cursor.fetchone()

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()


def delete_application(connection, application_id):

    cursor = connection.cursor()

    try:
        query = """
        DELETE FROM applications
        WHERE id = %s
        """

        cursor.execute(query, (application_id,))

        if cursor.rowcount == 0:
            return False

        connection.commit()

        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()