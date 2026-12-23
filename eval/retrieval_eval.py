"""Measures how often retrieval finds the right FAQ entry.

    python src/store.py             # build the database first
    python eval/retrieval_eval.py   # uses the OpenAI embeddings API, costs well under a cent
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.chdir(ROOT)  # store.py opens chroma_db relative to the project folder
sys.path.insert(0, str(ROOT / "src"))
from ingest import load_document, chunk_by_qa
from retrieve import retrieve_relevant_chunks

LOCATION = "Where are you located?"
HOURS = "What are your opening hours?"
MONDAY = "Are you open on Mondays?"
WEEKEND = "Are you open late on weekends?"
ORDER = "How can I order from you?"
DELIVERY = "Do you offer home delivery or pickup?"
EAT_IN = "Can I eat at the restaurant?"
TRACK = "Can I track my order?"
FOOD = "What kind of food do you serve?"
CATERING = "Do you offer catering?"
CUSTOM_MENU = "Can I get a custom menu for my catering order?"
BUFFET = "Can you set up the buffet for my event?"
SIGNATURE = "What is your signature dish?"
NOTICE = "How much notice do you need for Mutton Dumpukht?"
CONTACT = "How can I contact you?"
HALAL = "Is your food halal?"

# (customer question, FAQ entries that answer it)
ANSWERABLE = [
    ("Where are you located?", [LOCATION, CONTACT]),
    ("What's your address?", [LOCATION, CONTACT]),
    ("How do I find you?", [LOCATION, CONTACT, EAT_IN]),
    ("Which part of Helsinki are you in?", [LOCATION, CONTACT, EAT_IN]),
    ("When do you open?", [HOURS]),
    ("What time do you close on Tuesday?", [HOURS]),
    ("Can I order food on Monday?", [MONDAY, HOURS]),
    ("Are you open late on Saturday?", [WEEKEND, HOURS]),
    ("Are you open on Sunday evening?", [WEEKEND, HOURS]),
    ("How do I place an order?", [ORDER]),
    ("Where can I place an order online?", [ORDER]),
    ("Do you have a website?", [ORDER]),
    ("Do you deliver?", [DELIVERY]),
    ("Can someone bring the food to my house?", [DELIVERY]),
    ("Can I come and pick up my food?", [DELIVERY]),
    ("Is there somewhere to sit and eat?", [EAT_IN]),
    ("How do I know when my food is on its way?", [TRACK]),
    ("What's on the menu?", [FOOD]),
    ("Do you have pizza?", [FOOD]),
    ("Can I get a kebab?", [FOOD]),
    ("Do you cater weddings?", [CATERING]),
    ("Do you do food for company parties?", [CATERING, CUSTOM_MENU]),
    ("Can we choose the dishes for our party?", [CUSTOM_MENU]),
    ("Can you set up a buffet for my event?", [BUFFET]),
    ("What dish are you best known for?", [SIGNATURE, FOOD]),
    ("What's your speciality?", [SIGNATURE, FOOD]),
    ("How long ahead do I order a whole lamb?", [NOTICE]),
    ("How many days before should I book the lamb?", [NOTICE]),
    ("What is your phone number?", [CONTACT, ORDER]),
    ("How do I get in touch with you?", [CONTACT]),
    ("Is the food halal?", [HALAL]),
    ("Who supplies your meat?", [HALAL]),
]
NOT_IN_FAQ = [
    "Do you sell sushi?",
    "Do you have parking?",
    "Do you have gluten-free options?",
    "How much does a large pizza cost?",
    "Do you have a kids' play area?",
    "Can I pay with cash?",
    "Are you hiring?",
]


def first_line(chunk):
    return chunk.splitlines()[0].strip()


def main():
    titles = {first_line(c) for c in chunk_by_qa(load_document("data/source_docs/faq.txt"))}
    unknown = {t for _, expected in ANSWERABLE for t in expected} - titles
    if unknown:
        sys.exit(f"These expected entries are not in faq.txt: {unknown}")

    first = top3 = 0
    print("NOT FIRST")
    for question, expected in ANSWERABLE:
        chunks, distances = retrieve_relevant_chunks(question, n_results=3)
        found = [first_line(c) for c in chunks]
        first += found[0] in expected
        top3 += any(t in expected for t in found)
        if found[0] not in expected:
            print(f"{distances[0]:.4f}  {question}  ->  {found[0]}")

    print("\nNOT IN FAQ")
    for question in NOT_IN_FAQ:
        chunks, distances = retrieve_relevant_chunks(question, n_results=1)
        print(f"{distances[0]:.4f}  {question}  ->  {first_line(chunks[0])}")

    print(f"\nRight entry first: {first}/{len(ANSWERABLE)}")
    print(f"Right entry in top 3: {top3}/{len(ANSWERABLE)}")


if __name__ == "__main__":
    main()
