def format_report(analyses):

    messages = []

    header = "📚 Research Agent Daily Summary\n\n"

    current = header

    for item in analyses:

        paper = item["paper"]
        analysis = item["analysis"]

        authors = ", ".join(paper["authors"])

        entry = (
            f"📄 <a href='{paper['url']}'>{paper['title']}</a>\n\n"
            f"👤 Authors:\n{authors}\n\n"
            f"🔗 Paper:\n{paper['url']}\n\n"
            f"⭐ {analysis.get('recommendation', 'N/A')}\n\n"
            f"📝 {analysis.get('summary', '')}\n\n"
            f"🎯 Why relevant:\n"
            f"{analysis.get('connection_to_research', '')}\n"
            "\n────────────────────\n\n"
        )

        if len(current) + len(entry) > 4000:
            messages.append(current)
            current = header

        current += entry

    if current != header:
        messages.append(current)

    return messages