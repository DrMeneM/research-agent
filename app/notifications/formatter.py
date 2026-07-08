def format_report(analyses):

    messages = []

    header = "📚 Research Agent Daily Summary\n\n"

    current = header

    for item in analyses:

        paper = item["paper"]
        analysis = item["analysis"]

        entry = (
            f"📄 {paper['title']}\n\n"
            f"⭐ {analysis.get('recommendation', 'N/A')}\n\n"
            f"📝 {analysis.get('summary', '')}\n\n"
            f"🎯 Why relevant:\n"
            f"{analysis.get('connection_to_research', '')}\n"
            "\n────────────────────\n\n"
        )

        if len(current) + len(entry) > 4000:
            messages.append(current)
            current = ""

        current += entry

    if current:
        messages.append(current)

    return messages