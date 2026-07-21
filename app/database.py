import sqlite3

DB_PATH = "./data/research.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_database():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS papers (
            id INTEGER PRIMARY KEY,
            arxiv_id TEXT UNIQUE,
            title TEXT,
            authors TEXT,
            abstract TEXT,
            url TEXT,
            published TEXT,
            source TEXT,
            relevance_score REAL,
            summary TEXT,
            analysis TEXT,
            status TEXT DEFAULT 'new',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    conn.commit()
    conn.close()

def paper_exists(arxiv_id):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT 1
        FROM papers
        WHERE arxiv_id = ?
        """,
        (arxiv_id,)
    )

    result = cursor.fetchone()

    conn.close()

    return result is not None


def paper_analyzed(arxiv_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT status
        FROM papers
        WHERE arxiv_id = ?
        """,
        (arxiv_id,)
    )

    result = cursor.fetchone()

    conn.close()

    if result is None:
        return False

    return result[0] in ("analyzed", "sent")


def save_paper(paper, analysis=None):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT OR IGNORE INTO papers
        (
            arxiv_id,
            title,
            authors,
            abstract,
            url,
            published,
            source,
            analysis,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            paper["arxiv_id"],
            paper["title"],
            paper["authors"],
            paper["abstract"],
            paper["url"],
            paper["published"],
            paper["source"],
            str(analysis) if analysis else None,
            "new"
        )
    )

    conn.commit()
    conn.close()

def update_status(arxiv_id, status):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE papers
        SET status = ?
        WHERE arxiv_id = ?
        """,
        (
            status,
            arxiv_id
        )
    )

    conn.commit()
    conn.close()

def get_top_papers(limit=10):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            arxiv_id,
            title,
            authors,
            abstract,
            url,
            analysis
        FROM papers
        ORDER BY relevance_score DESC
        LIMIT ?
        """,
        (limit,)
    )

    rows = cursor.fetchall()

    conn.close()

    results = []

    for row in rows:

        results.append(
            {
                "paper": {
                    "arxiv_id": row[0],
                    "title": row[1],
                    "authors": row[2].split(", "),
                    "abstract": row[3],
                    "url": row[4]
                },
                "analysis": eval(row[5]) if row[5] else {}
            }
        )

    return results