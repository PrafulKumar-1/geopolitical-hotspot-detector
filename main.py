import spacy
from collections import Counter
import pandas as pd

def analyze_news(news_articles):
    """
    Analyzes a list of news articles to identify and rank geopolitical hotspots.

    Args:
        news_articles: A list of strings, where each string is a news article.

    Returns:
        A Pandas DataFrame containing the ranked geopolitical hotspots and their scores.
    """

    nlp = spacy.load("en_core_web_sm")  # Load the English language model

    entity_counts = Counter()

    for article in news_articles:
        doc = nlp(article)
        for ent in doc.ents:
            if ent.label_ in ["GPE", "ORG", "PERSON"]:  # Filter for geopolitical entities
                entity_counts[ent.text] += 1

    # Create a DataFrame for analysis
    entity_data = []
    for entity, count in entity_counts.items():
        entity_data.append({"Entity": entity, "Count": count})

    df = pd.DataFrame(entity_data)
    df = df.sort_values(by="Count", ascending=False)
    df = df.reset_index(drop=True)

    return df

if __name__ == "__main__":
    # Synthetic news articles (replace with actual data source)
    news_articles = [
        "Tensions are rising between Ukraine and Russia. NATO is closely monitoring the situation.",
        "The United States has imposed sanctions on Russia due to the conflict in Ukraine.",
        "President Biden met with the leaders of France and Germany to discuss the crisis in Ukraine.",
        "China has expressed concerns over the escalating tensions between Russia and Ukraine.",
        "The United Nations is calling for a peaceful resolution to the conflict in Ukraine.",
        "Russia denies any involvement in the destabilization of Ukraine.",
        "France is providing humanitarian aid to Ukraine.",
        "Germany is considering further economic sanctions against Russia.",
        "The United States condemns Russia's actions in Ukraine.",
        "China urges dialogue between Russia and Ukraine."
    ]

    # Analyze the news articles
    hotspot_ranking = analyze_news(news_articles)

    # Print the ranking
    print("Geopolitical Hotspot Ranking:")
    print(hotspot_ranking)