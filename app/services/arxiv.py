import feedparser
from urllib.parse import quote
from app.database import paper_exists, save_paper, paper_analyzed

def search_arxiv(query,max_results=20):

    encoded = quote(query)

    url = (
        "https://export.arxiv.org/api/query?"
        f"search_query=all:{encoded}"
        f"&start=0"
        f"&max_results={max_results}"
        "&sortBy=submittedDate"
        "&sortOrder=descending"
    )

    feed = feedparser.parse(url)

    papers = []

    for entry in feed.entries:

        papers.append(
            {
                "title":
                    entry.title.replace(
                        "\n",
                        " "
                    ),

                "abstract":
                    entry.summary.replace(
                        "\n",
                        " "
                    ),

                "authors": ", ".join(
                        a.name
                        for a in entry.authors
                    ),

                "url":
                    entry.link,

                "arxiv_id":
                    entry.id.split("/abs/")[-1].split("v")[0],

                "published":
                    entry.published,

                "source":
                    "arxiv"
            }
        )

    new_papers = []

    for paper in papers:

        identifier = paper["arxiv_id"]

        exists = paper_exists(identifier)

        #print(identifier, exists)

        if not exists:
            #print("ADDING", identifier)
            new_papers.append(paper)


    return new_papers
