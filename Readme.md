# Enrichment Agent

AI-powered GTM enrichment agent built using Llama 8B models, web search augmentation, and Python.

The system takes structured prospect data as input and generates:
- Prospect pain points
- Business triggers
- Personalized email openers
- Product positioning angles
- Relevant CTAs

Designed for outbound, GTM, and revenue teams that care about contextual personalization instead of generic AI-generated outreach.

---

## Why This Exists

Most enrichment tools generate surface-level personalization that sounds automated within seconds.

This agent is designed differently.

Instead of blindly generating text, the workflow attempts to mimic how a strong human SDR or researcher approaches prospect understanding:
- Gather context
- Infer likely business priorities
- Identify operational or strategic triggers
- Connect those signals to a relevant product narrative

This creates outputs that are:
- Easier to trust
- Easier to verify manually
- More usable in real outbound workflows
- Significantly more contextual

The objective is not to sound “AI-powered.”  
The objective is to produce outreach context that actually feels relevant.

---

## Features

- CSV-based batch enrichment
- Web-assisted prospect research
- Pain point inference
- Trigger identification
- AI-generated personalized email openers
- Contextual product pitch generation
- Relevant CTA generation
- Structured output pipeline
- Human-style reasoning workflow

---

## Tech Stack

| Component | Details |
|---|---|
| LLM | Llama 8B |
| Language | Python |
| Enrichment | Web Search Augmentation |
| Input | CSV |
| Output | Structured Outreach Insights |

---

## Workflow

```text
CSV Input
   ↓
Prospect Parsing
   ↓
Web Context Retrieval
   ↓
Pain Point Identification
   ↓
Trigger Detection
   ↓
Personalized Opener Generation
   ↓
Product Positioning
   ↓
CTA Generation
```

---

## Example Input

```csv
name,company,role
John Doe,Acme,VP Sales
Sarah Lee,FinEdge,Head of Operations
```

---

## Example Output

```json
{
  "name": "John Doe",
  "company": "Acme",
  "role": "VP Sales",
  "pain_points": [
    "Low outbound conversion efficiency",
    "Difficulty scaling personalization"
  ],
  "triggers": [
    "Recent GTM hiring",
    "Expansion into enterprise accounts"
  ],
  "email_opener": "Noticed Acme has been expanding its outbound motion recently...",
  "pitch_angle": "Helping sales teams scale high-context personalization without increasing SDR workload.",
  "cta": "Worth exploring if this is a current priority for your team?"
}
```

---

## Design Philosophy

This project optimizes for:
- Signal over verbosity
- Human-readable reasoning
- Fast manual validation
- Practical GTM relevance
- Operational usefulness

The system intentionally avoids:
- Generic personalization
- Buzzword-heavy enrichment
- Unverifiable AI assumptions
- Over-automated messaging patterns

---

## Running Locally

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/enrichment_agent.git
cd enrichment_agent
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Agent

```bash
python main.py
```

---

## Project Structure

```text
enrichment_agent/
│
├── data/               # Input CSV files
├── outputs/            # Generated enrichment outputs
├── prompts/            # Prompt templates
├── utils/              # Helper utilities
├── main.py             # Entry point
├── requirements.txt
└── README.md
```

---

## Use Cases

- Outbound prospecting
- SDR workflows
- Founder-led sales
- GTM automation
- Revenue operations support
- Lead enrichment pipelines

---

## Future Improvements

- CRM integrations
- Multi-source enrichment
- Agent memory
- Multi-agent orchestration
- Feedback-driven personalization tuning
- Multi-channel outreach generation

---

## Core Idea

Better outbound is not about generating more words.

It is about generating context people actually relate to.