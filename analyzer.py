import os
import json
from google import genai
from google.genai import types
from pydantic import BaseModel, Field
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()

# Exact JSON schema the AI must return
class PsycheSnapshot(BaseModel):
    cognitive_framing: str = Field(description="How they interpret the situation (e.g., victim mindset, main-character delusion, objective problem-solving).")
    locus_of_control: int = Field(description="Score from 1 (blaming outside forces/fate) to 10 (taking healthy personal responsibility).")
    coping_mechanism: str = Field(description="How they process emotion (e.g., deflection, self-martyrdom, vulnerability, emotional regulation).")
    emotional_regulation_score: int = Field(description="Score from 1 (impulsive/overwhelmed) to 10 (grounded/calm under pressure).")
    execution_pattern: str = Field(description="Action taken or planned (e.g., soloing everything, avoidance, asking for help, strategic planning).")
    arc_stage_summary: str = Field(description="A 2-sentence third-person narrative summary of their mental state in this moment.")

def analyze_entry(text, past_summaries=None):
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    history_context = "No previous entries yet."
    if past_summaries:
        history_context = "\n".join([f"- Entry {i+1}: {s}" for i, s in enumerate(past_summaries)])

    prompt = f'''
    You are an expert behavioral psychologist analyzing how a person or fictional character thinks, processes stress, and executes actions over time.

    Past Psychological Context:
    {history_context}

    Current Entry to Analyze:
    "{text}"

    Analyze the current entry across Thinking, Processing, and Execution. Compare against past entries if present to note recurring loops or maturity shifts.
    '''

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=PsycheSnapshot,
            temperature=0.3
        )
    )
    return json.loads(response.text)

def generate_arc_review(entries):
    if len(entries) < 2:
        return "Log at least 2 entries to generate a longitudinal Arc Comparison."

    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    timeline_text = ""
    for i, e in enumerate(entries):
        a = e["analysis"]
        timeline_text += f"Stage {i+1} ({e['timestamp']}): {a['arc_stage_summary']} | Coping: {a['coping_mechanism']} | Execution: {a['execution_pattern']}\n"

    prompt = f'''
    Review this chronological psychological timeline and write a sharp, insightful analysis of how this individual's psyche has evolved.
    Highlight:
    1. How their thinking and locus of control shifted.
    2. What maladaptive loops they broke (or are still stuck in).
    3. How their execution under pressure changed.

    Timeline:
    {timeline_text}
    '''

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text
