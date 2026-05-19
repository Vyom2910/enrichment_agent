from duckduckgo_search import DDGS

def clean_text(text):
    return text.encode("utf-8", errors="ignore").decode("utf-8")

def search_context(name, role, company, max_results=5):
    query = f"{name} {role} {company}"
    snippets = []

    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=max_results):
            body = r.get("body", "")
            snippets.append(clean_text(body))

    context = " ". join(snippets)
    return context[:2000]
