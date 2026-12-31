def create_candidate(connection, candidate_data):

    cursor = connection.cursor(dictionary=True)

    try:
        query = """
        INSERT INTO candidates
        (
            full_name,
            email,
            phone,
            total_experience
        )
        VALUES (%s, %s, %s, %s)
        """

        values = (
            candidate_data["full_name"],
            candidate_data["email"],
            candidate_data.get("phone"),
            candidate_data.get("total_experience", 0)
        )

        cursor.execute(query, values)

        candidate_id = cursor.lastrowid

        connection.commit()

        cursor.execute(
            "SELECT * FROM candidates WHERE id = %s",
            (candidate_id,)
        )

        return cursor.fetchone()

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()


def get_all_candidates(connection, limit=20, offset=0):

    cursor = connection.cursor(dictionary=True)

    try:
        query = """
        SELECT *
        FROM candidates
        ORDER BY created_at DESC
        LIMIT %s OFFSET %s
        """

        cursor.execute(query, (limit, offset))

        return cursor.fetchall()

    finally:
        cursor.close()


def get_candidate_by_id(connection, candidate_id):

    cursor = connection.cursor(dictionary=True)

    try:
        query = "SELECT * FROM candidates WHERE id = %s"

        cursor.execute(query, (candidate_id,))

        return cursor.fetchone()

    finally:
        cursor.close()


def update_candidate(connection, candidate_id, candidate_data):

    cursor = connection.cursor(dictionary=True)

    try:
        allowed_fields = [
            "full_name",
            "email",
            "phone",
            "total_experience"
        ]

        update_fields = []
        values = []

        for field, value in candidate_data.items():

            if field in allowed_fields:
                update_fields.append(field + " = %s")
                values.append(value)

        if not update_fields:
            return None

        values.append(candidate_id)

        query = (
            "UPDATE candidates SET "
            + ", ".join(update_fields)
            + " WHERE id = %s"
        )

        cursor.execute(query, tuple(values))

        if cursor.rowcount == 0:
            cursor.execute(
                "SELECT * FROM candidates WHERE id = %s",
                (candidate_id,)
            )
            return cursor.fetchone()

        connection.commit()

        cursor.execute(
            "SELECT * FROM candidates WHERE id = %s",
            (candidate_id,)
        )

        return cursor.fetchone()

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()


def delete_candidate(connection, candidate_id):

    cursor = connection.cursor()

    try:
        query = "DELETE FROM candidates WHERE id = %s"

        cursor.execute(query, (candidate_id,))

        if cursor.rowcount == 0:
            return False

        connection.commit()

        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()