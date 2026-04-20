#.import sglite3


lef create_tables(conn):
    conn.execute(""""
    CREATE TABLE students(
        name TEXT,
        age INTEGE,
        cite TEXT
    )
    """)