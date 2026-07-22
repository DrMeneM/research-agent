import sqlite3
import json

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
        INSERT INTO papers
        (
            arxiv_id,
            title,
            authors,
            abstract,
            url,
            published,
            source,
            relevance_score,
            analysis,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)

        ON CONFLICT(arxiv_id) DO UPDATE SET
            relevance_score = excluded.relevance_score,
            analysis = COALESCE(excluded.analysis, papers.analysis),
            status = CASE
                WHEN papers.status = 'sent' THEN 'sent'
                WHEN excluded.analysis IS NOT NULL THEN 'analyzed'
                ELSE papers.status
            END
        """,
        (
            paper["arxiv_id"],
            paper["title"],
            json.dumps(paper["authors"]),
            paper["abstract"],
            paper["url"],
            paper["published"],
            paper["source"],
            paper["relevance_score"],
            json.dumps(analysis) if analysis else None,
            "analyzed" if analysis else "new"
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
            published,
            source,
            relevance_score,
            analysis
        FROM papers
        WHERE status IN ('analyzed','sent')
        ORDER BY relevance_score DESC
        LIMIT ?
        """,
        (limit,)
    )

    rows = cursor.fetchall()

    conn.close()

    papers = []

    for row in rows:

        papers.append(
            {
                "paper": {
                    "arxiv_id": row[0],
                    "title": row[1],
                    "authors": json.loads(row[2]),
                    "abstract": row[3],
                    "url": row[4],
                    "published": row[5],
                    "source": row[6],
                    "relevance_score": row[7]
                },
                "analysis": json.loads(row[8]) if row[8] else {}
            }
        )

    return papers