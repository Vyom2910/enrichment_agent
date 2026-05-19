import pandas as pd
from agent.search import search_context
from agent.prompt import build_prompt
from agent.enrich import enrich_with_llm

INPUT_PATH = "input/leads.csv"
OUTPUT_PATH = "output/enriched_leads.csv"

def run_pipeline():
    df = pd.read_csv(INPUT_PATH)

    pain_points = []
    triggers = []
    email_openers = []
    pitch_angles = []
    email_subjects = []
    email_bodies = []
    linkedin_openers = []
    ctas = []
    lead_scores = []


    for _, row in df.iterrows():
        context = search_context(row["name"], row["role"], row["company"])
        prompt = build_prompt(row["name"], row["role"], row["company"], context)
        enrichment = enrich_with_llm(prompt)

        pain_points.append(enrichment["pain_points"])
        triggers.append(enrichment["trigger"])
        email_openers.append(enrichment["email_opener"])
        pitch_angles.append(enrichment["pitch_angle"])


    df["pain_points"] = pain_points
    df["trigger"] = triggers
    df["email_opener"] = email_openers
    df["pitch_angle"] = pitch_angles


    df.to_csv(OUTPUT_PATH, index=False)
    print("Enrichment pipeline completed.")

if __name__ == "__main__":
    run_pipeline()
