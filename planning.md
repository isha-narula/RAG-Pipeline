# Project 1 Planning: The Unofficial Guide

> Write this document before you write any pipeline code.
> Your spec and architecture diagram are what you'll use to direct AI tools (Claude, Copilot, etc.) to generate your implementation — the more specific they are, the more useful the generated code will be.
> Update the Retrieval Approach and Chunking Strategy sections if you change your approach during implementation.
> Update this file before starting any stretch features.

---

## Domain

<!-- What domain did you choose? Why is this knowledge valuable and hard to find through official channels? -->

This project focuses on restaurants, cafés, food courts, dessert shops, and other dining establishments located near the University of Washington (UW) Seattle campus. The objective is to provide students, faculty, staff, and visitors with comprehensive information about nearby food options, including cuisine types, price ranges, operating hours, dietary accommodations, customer ratings, and proximity to campus.

---

## Documents

<!-- List your specific sources: URLs, subreddit names, forum threads, or file descriptions.
     Aim for at least 10 sources that together cover different subtopics or perspectives within your domain. -->

https://www.yelp.com/search?find_desc=American+Food&find_loc=University+District%2C+Seattle%2C+WA+98105
https://seattle.eater.com/maps/best-italian-food-in-seattle
https://udistrictseattle.com/business-category/vietnamese
https://www.reddit.com/r/udub/comments/eq9osr/best_pho_place_on_the_ave/
https://www.theinfatuation.com/seattle/guides/best-vietnamese-restaurants-seattle
https://www.opentable.com/cuisine/best-indian-restaurants-university-district-wa
https://www.reddit.com/r/udub/comments/1kb8kzm/best_indian_spot_near_uw/
https://uvillage.com/business-category/cafe-sweets/
https://www.reddit.com/r/udub/comments/1q6v7b8/popular_cafe_among_uw_community_student/
https://www.yelp.com/search?find_desc=Coffee+Near+University+Of+Washington&find_loc=Seattle%2C+WA

---

## Chunking Strategy

<!-- How will you split documents into chunks?
     State your chunk size (in tokens or characters), overlap size, and explain why those
     numbers fit the structure of your documents.
     A review-heavy corpus warrants different chunking than a long FAQ. -->

**Chunk size:** 250 tokens

**Overlap:** 50 tokens

**Reasoning:**

---

## Retrieval Approach

<!-- Which embedding model are you using (e.g., all-MiniLM-L6-v2 via sentence-transformers)?
     How many chunks will you retrieve per query (top-k)?
     If you were deploying this for real users and cost wasn't a constraint, what tradeoffs
     would you weigh in choosing a different embedding model — context length, multilingual
     support, accuracy on domain-specific text, latency? -->

**Embedding model:**

text-embedding-3-small
text-embedding-3-large
all-MiniLM-L6-v2
bge-small-en-v1.5
bge-base-en-v1.5
e5-base-v2

**Top-k:**

**Production tradeoff reflection:**

---

## Evaluation Plan

<!-- List your 5 test questions with their expected correct answers.
     Questions should be specific enough that you can judge whether the system's response
     is right or wrong. "What are good dining halls?" is too vague.
     "What do students say about wait times at [dining hall name] during lunch?" is testable. -->

| #   | Question | Expected answer |
| --- | -------- | --------------- |
| 1   |          |                 |
| 2   |          |                 |
| 3   |          |                 |
| 4   |          |                 |
| 5   |          |                 |

---

## Anticipated Challenges

<!-- What could go wrong? Name at least two specific risks with reasoning.
     Consider: noisy or inconsistent documents, missing source attribution, off-topic
     retrieval, chunks that split key information across boundaries. -->

1.

2.

## Architecture

<!-- Draw a diagram of your pipeline showing the five stages:
     Document Ingestion → Chunking → Embedding + Vector Store → Retrieval → Generation
     Label each stage with the tool or library you're using.
     You can use ASCII art, a Mermaid diagram, or embed a sketch as an image.
     You'll use this diagram as context when prompting AI tools to implement each stage. -->

Document Loader ---> Extract Text ---> Chunk Text ---> Generate Embeddings -->
Store in Vector Database

## AI Tool Plan

<!-- For each part of the pipeline below, describe:
     - Which AI tool you plan to use (Claude, Copilot, ChatGPT, etc.)
     - What you'll give it as input (which sections of this planning.md, which requirements)
     - What you expect it to produce
     - How you'll verify the output matches your spec

     "I'll use AI to help me code" is not a plan.
     "I'll give Claude my Chunking Strategy section and ask it to implement chunk_text()
     with my specified chunk size and overlap" is a plan. -->

**Milestone 3 — Ingestion and chunking:**

**Milestone 4 — Embedding and retrieval:**

**Milestone 5 — Generation and interface:**
