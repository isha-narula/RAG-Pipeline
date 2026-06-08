# The Unofficial Guide — Project 1

> **How to use this template:**
> Complete each section _after_ you've built and tested the corresponding part of your system.
> Do not write placeholder text — if a section isn't done yet, leave it blank and come back.
> Every section below is required for submission. One-liners will not receive full credit.

---

## Domain

This guide provides an overview of popular dining options located near campus, including a wide range of cuisines such as American, Italian,Vietnamese and Indian. You'll also find cafés, bakeries, dessert shops, bubble tea establishments, vegetarian and vegan-friendly restaurants, as well as late-night dining options.

---

## Document Sources

<!-- List every source you collected documents from.
     Be specific: include URLs, subreddit names, forum thread titles, or file names.
     Aim for variety — sources that together cover different subtopics or perspectives. -->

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

## Chunking Strategy

<!--Token Chunking--!>
<!--Sentence Chunking--!>
<!--Fixed Size Chunking--!>


<!-- Describe your chunking approach with enough specificity that someone else could reproduce it.
     Include:
     - Chunk size (characters or tokens) and why that size fits your documents
     - Overlap size and why (or why not) you used overlap
     - Any preprocessing you did before chunking (e.g., stripping HTML, removing headers)
     - What your final chunk count was across all documents -->

**Chunk size:**
chunk_size = 500 tokens

**Overlap:**
overlap_size = 50 tokens

**Why these choices fit your documents:**''

We used a fixed-size chunking strategy with a chunk size of 512 tokens and an overlap of 50 tokens. This size provided sufficient context for retrieval while keeping chunks focused on a single topic. Prior to chunking, HTML tags and duplicate headers were removed. The final corpus produced N chunks across all documents.

**Final chunk count:**
Document 1 → 120 chunks
Document 2 → 80 chunks
Document 3 → 50 chunks

---

## Embedding Model

<!-- Name the embedding model you used and explain your choice.
     Then answer: if you were deploying this system for real users and cost wasn't a constraint,
     what tradeoffs would you weigh in choosing a different model?
     Consider: context length limits, multilingual support, accuracy on domain-specific text,
     latency, and local vs. API-hosted. -->

**Model used:**
If you're documenting a RAG pipeline, the answer depends on
the embedding model you actually used. Common examples include:

text-embedding-3-small
text-embedding-3-large
all-MiniLM-L6-v2
bge-small-en-v1.5
bge-base-en-v1.5
e5-base-v2

**Production tradeoff reflection:**

## Grounded Generation

<!-- Explain how your system enforces grounding — how does it prevent the LLM from answering
     beyond the retrieved documents?
     Describe both your system prompt (what instruction you gave the model) and any structural
     choices (e.g., how you formatted the context, whether you filtered low-relevance chunks).
     Do not just say "I told it to use the documents" — show the actual instruction or explain
     the mechanism. -->

Grounded generation means the LLM is required to generate answers based on information retrieved from trusted sources (documents, databases, knowledge bases) rather than relying solely on its pretrained knowledge.
RAG system reduces, detects and rejects unsupported answers.

**System prompt grounding instruction:**

**How source attribution is surfaced in the response:**

---

## Evaluation Report

<!-- Run your 5 test questions from planning.md through your system and record the results.
     Be honest — a partially accurate or inaccurate result that you explain well is more
     valuable than a suspiciously perfect result. -->

**Retrieval quality:** Relevant / Partially relevant / Off-target  
**Response accuracy:** Accurate / Partially accurate / Inaccurate

## Failure Case Analysis

<!-- Identify at least one question where retrieval or generation did not work as expected.
     Write a specific explanation of *why* it failed, tied to a part of the pipeline.

     "The answer was wrong" is not an explanation.

     "The relevant information was split across a chunk boundary, so retrieval returned
     only half the context — the model didn't have enough to answer correctly" is an explanation.

     "The embedding model treated the professor's nickname as out-of-vocabulary and returned
     results from an unrelated review" is an explanation. -->

**Question that failed:**

**What the system returned:**

**Root cause (tied to a specific pipeline stage):**

**What you would change to fix it:**

---

## Spec Reflection

<!-- Reflect on how planning.md shaped your implementation.
     Answer both questions with at least 2–3 sentences each. -->

**One way the spec helped you during implementation:**

**One way your implementation diverged from the spec, and why:**

## AI Usage

<!-- Describe at least 2 specific instances where you used an AI tool during this project.
     For each: what did you give the AI as input, what did it produce, and what did you
     change, override, or direct differently?

     "I used Claude to help me code" is not sufficient.
     "I gave Claude my Chunking Strategy section from planning.md and asked it to implement
     chunk_text(). It returned a function using a fixed character split. I overrode the
     chunk size from 500 to 200 because my documents are short reviews, not long guides." -->

**Instance 1**

- _What I gave the AI:_
- _What it produced:_
- _What I changed or overrode:_

**Instance 2**

- _What I gave the AI:_
- _What it produced:_
- _What I changed or overrode:_
