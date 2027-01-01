def update_candidate_resume(connection, candidate_id, resume_path):

    cursor = connection.cursor(dictionary=True)

    try:
       
        cursor.execute(
            """
            SELECT id, resume_path
            FROM candidates
            WHERE id = %s
            """,
            (candidate_id,)
        )

        candidate = cursor.fetchone()

        if candidate is None:
            return None

        old_resume_path = candidate["resume_path"]

        
        cursor.execute(
            """
            UPDATE candidates
            SET resume_path = %s
            WHERE id = %s
            """,
            (resume_path, candidate_id)
        )

        connection.commit()

        return {
            "found": True,
            "old_resume_path": old_resume_path
    }

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()