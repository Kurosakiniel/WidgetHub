
from app.database.db import get_connection


def create_widget(name, url):
    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO widgets (name, url)
            VALUES (?, ?)
            """,
            (name, url)
        )
        return cursor.lastrowid


def get_all_widgets():
    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM widgets ORDER BY id DESC"
        ).fetchall()


def get_widget(widget_id):
    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM widgets WHERE id = ?",
            (widget_id,)
        ).fetchone()


def update_widget(widget_id, name, url):
    with get_connection() as connection:
        connection.execute(
            """
            UPDATE widgets
            SET name = ?, url = ?
            WHERE id = ?
            """,
            (name, url, widget_id)
        )


def delete_widget(widget_id):
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM widgets WHERE id = ?",
            (widget_id,)
        )


def toggle_widget(widget_id):
    with get_connection() as connection:
        connection.execute(
            """
            UPDATE widgets
            SET active = CASE
                WHEN active = 1 THEN 0
                ELSE 1
            END
            WHERE id = ?
            """,
            (widget_id,)
        )


def update_widget_geometry(
    widget_id,
    position_x,
    position_y,
    width,
    height
):
    with get_connection() as connection:
        connection.execute(
            """
            UPDATE widgets
            SET position_x = ?,
                position_y = ?,
                width = ?,
                height = ?
            WHERE id = ?
            """,
            (
                position_x,
                position_y,
                width,
                height,
                widget_id
            )
        )
