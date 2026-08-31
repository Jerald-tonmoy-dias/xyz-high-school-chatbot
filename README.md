# XYZ High School Chatbot

This is a **practice project**: a small parent-facing chatbot for a fictional school, **XYZ High School**. The goal was to practice the full path from spotting a real communication problem to proposing a solution, listing features and benefits, and shipping a working text prototype in Python with spaCy.

The project contains one script: `chatbot.py`.

---

## How this project was approached

Work followed a simple order, the same way you would pitch and then build a tool for a school:

1. **Identify the problem** — what is broken for parents and staff, and why it matters.
2. **Propose a solution** — what a chatbot is, why spaCy, and what this first version will (and will not) do.
3. **Define key features** — the few capabilities that actually address the problem.
4. **Explain the benefits** — who gains what (parents, staff, students, the school).
5. **Build a prototype** — load a language model, detect intent from a sentence, return a clear answer.

That last step is what `chatbot.py` does. The sections below keep the planning in one place so the code is not just a demo with no story.

---

## Scenario

XYZ High School is a large public high school with over 2,000 students. It has a website with basic information, but the site is not very user-friendly, and parents often cannot find what they need. The school is also rolling out new initiatives: an after-school program, updated academic requirements, and a revised code of conduct.

Parents frequently call the office for simple questions — school hours, upcoming events, contact details, policies. Staff are overwhelmed. Parents wait on hold. A chatbot is a way to take those routine questions off the phone line and still keep families informed.

---

## Problem statement

XYZ High School is a large public high school with over 2,000 students and several new initiatives, including an after-school program, updated academic requirements, and a revised code of conduct. The school website provides basic information, but it is not user-friendly, so parents struggle to find hours, events, and policies. They often call the office for simple questions and wait on hold for long periods, which overwhelms staff and delays answers. This poor communication causes frustration and weaker parent engagement. A chatbot could give parents instant answers and free the office to handle more complex issues.

In short:

- **What is broken:** hard-to-search website, high call volume, long hold times, repeated FAQs.
- **Who is hurt:** parents (slow answers, missed information), staff (routine calls crowd out harder work), students (less informed families).
- **Why a chatbot:** 24/7 answers to common questions without waiting on the office.

---

## Proposed solution

A **chatbot** is a program that simulates conversation: the user types a question, the program figures out what they want, and it replies in plain language. Instead of a phone call or hunting through the website, a parent would chat about hours, events, new programs, and policies and get an instant reply at any time of day. That should cut hold times and free office staff from the same questions over and over.

This prototype uses **spaCy**, a Python natural language processing (NLP) library. SpaCy is a good fit because it can tokenize and interpret everyday language so the bot can recognize what a parent is asking. In this first phase, spaCy is the chatbot’s “brain”: it breaks the sentence into words, the code maps those words to an **intent**, and a stored response is returned.

This version does **not** live on the school website. Later it could be wired up with:

- a web framework such as Flask or Django
- a messaging tool such as Facebook Messenger or Slack
- a chatbot platform that embeds on the site

Starting with spaCy keeps the first version focused. Website integration can come in a later iteration.

---

## Key features

The bot is meant for XYZ High School parents. Answers stay in plain language so no training is required.

- **Instant FAQs** — Hours, contact details, calendar, and policies in seconds instead of waiting on hold.
- **Event updates** — Upcoming events, parent-teacher nights, deadlines, and new program dates so families do not miss information.
- **Resource guidance** — Point parents to the right pages for after-school programs, sports, lunch menus, or the code of conduct.
- **Simple school tasks** (planned for a later version) — Report an absence, send a short office inquiry, or request a teacher or counselor appointment.
- **Always available** — Works after the office closes.

Together, these give parents faster answers and give staff more time for complex needs.

**What this prototype actually answers today:** school hours, contact information, the principal’s name, and holiday / closing dates. The other features above are the product direction; the script is a first slice of that.

---

## Benefits

- **Faster communication** — Parents get answers without long hold times or hunting through a confusing website, so fewer routine calls reach the office.
- **More efficient staff** — Automating FAQs about hours, events, and policies frees office workers to handle complex issues and give personal support.
- **Stronger parent engagement** — Easy access to new programs, academic requirements, and the code of conduct helps families stay involved instead of missing updates.
- **Better student support** — When parents are informed, students benefit from a stronger home and school partnership.
- **Around-the-clock help** — Questions after hours, on weekends, and at busy times like the start of the school year.
- **Lighter website load** — Handling common questions in chat can reduce extra site traffic during peak periods.

---

## How the prototype works

This is **not** a generative chatbot (it does not invent answers). It uses keyword intent matching:

```
You type a question
        ↓
spaCy tokenizes the text (splits it into words)
        ↓
get_intent() looks at each word
        ↓
If a known keyword is found, return an intent name
        ↓
get_response() returns the stored reply for that intent
```

| Keywords in the question | Intent | Reply |
|--------------------------|--------|--------|
| hours, schedule, times | `get_school_hours` | School starts at 8:00 AM and ends at 3:00 PM. |
| contact, phone | `get_contact_info` | Address at 1 Main St.; office phone 123-456-7890. |
| principal | `get_principal_name` | The principal's name is Dr. Example Principal. |
| holidays, vacations, closings | `get_holiday_list` | Closed Nov 10–12, Dec 30–Jan 4, Jan 15, Feb 19, Apr 6–10. |
| no match | `unknown` | Sorry, I didn't understand that. Can you please rephrase? |

`get_intent` checks every token in the sentence, so a question like “When are the school **holidays** this year?” still matches. If nothing matches after the full loop, the bot asks the user to rephrase.

---

## Project layout

```
ai-chat-bot/
├── chatbot.py    # load spaCy, detect intent, print a reply
└── README.md     # this file
```

---

## Setup

Python 3.12+ recommended.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install spacy==3.7.2
python -m spacy download en_core_web_sm
```

On Windows, activate with `.venv\Scripts\activate` instead of `source .venv/bin/activate`.

---

## Run

```bash
source .venv/bin/activate
python chatbot.py
```

Example questions:

- What are the school hours?
- How can I contact the office?
- Who is the principal?
- When are the school holidays this year?
- Can I get a list of holidays?
- When will my daughter have vacations during the school year?
- When are closings this year?

Type `quit`, `exit`, or `q` to stop.

---

## What this practice project does not do yet

- No trained intent classifier — only keyword lists.
- Only four live topics (hours, contact, principal, holidays).
- Terminal only — not on a website or messenger.
- Sample data (principal name, address, holiday list) is fictional.

A later version could add more FAQs, better matching (lemmas, phrases, or a classifier), and a Flask or Django page so parents can use it in a browser.
