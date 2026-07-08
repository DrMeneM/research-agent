import sqlite3

DB_PATH = "./data/research.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_database():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS papers (

    id TEXT PRIMARY KEY,
    title TEXT,
    abstract TEXT,
    authors TEXT,
    url TEXT,
    published TEXT,

    analyzed INTEGER DEFAULT 0,
    sent INTEGER DEFAULT 0

    )
    """)

    conn.commit()
    conn.close()


def paper_exists(identifier):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT 1 FROM papers
        WHERE id = ?
        """,
        (identifier,)
    )

    result = cursor.fetchone()

    conn.close()

    return result is not None


def paper_analyzed(identifier):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT analyzed
        FROM papers
        WHERE id = ?
        """,
        (identifier,)
    )

    result = cursor.fetchone()

    conn.close()

    if result is None:
        return False

    return result[0] == 1


def save_paper(paper):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT OR IGNORE INTO papers
        (
            id,
            title,
            abstract,
            authors,
            url,
            published
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            paper["arxiv_id"],
            paper["title"],
            paper["abstract"],
            ",".join(paper["authors"]),
            paper["url"],
            paper["published"]
        )
    )

    conn.commit()
    conn.close()

def mark_analyzed(identifier):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE papers
        SET analyzed = 1
        WHERE id = ?
        """,
        (identifier,)
    )

    conn.commit()
    conn.close()