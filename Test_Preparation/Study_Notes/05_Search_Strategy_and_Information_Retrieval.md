# Chapter 5: Search Strategy and Information Retrieval

> **Course:** Digital Reference and Information Analytics (IML302)  
> **CLO Alignment:** CLO1 (Identify information reference services, sources and systems)  
> **Key Reference:** Cassell & Hiremath (2023), Chapter 18  

---

## 5.1 The Information Retrieval (IR) Process

* **Search Strategy:** A systematically planned query pathway and set of logical search commands designed to retrieve relevant information while minimizing irrelevant noise from a retrieval system or database.
* **Information Need vs. Query Formulation:** Patrons express information needs in natural language prose, while search engines and bibliographic databases operate on formal indexing languages, controlled vocabularies, and Boolean mathematical logic.

---

## 5.2 The Five Steps of Formulating a Search Strategy

```
Steps in Search Strategy Formulation
1. Analyze the Request & Identify Core Concepts
2. Brainstorm Synonyms, Alternate Spellings & Related Terms
3. Select Search Operators (Boolean, Truncation, Nesting)
4. Choose the Target Database & Execute Initial Search
5. Evaluate Results & Iteratively Reformulate
```

### Step 1: Concept Breakdown
Identify independent conceptual facets. Discard stop words (*the, in, of, on, what, how*).
* *Scenario:* *"The impact of social media addiction on the academic performance of university students."*
  * **Concept 1:** Social media addiction
  * **Concept 2:** Academic performance
  * **Concept 3:** University students

### Step 2: Synonym Expansion (Vocabulary Table)

| Concept 1: Channel / Condition | Concept 2: Outcome / Metric | Concept 3: Target Population |
|:---|:---|:---|
| "Social media" OR "social network*" | "Academic performance" | "University students" |
| "Social media addiction" OR "problematic smartphone use" | "GPA" OR "academic achievement" | "Undergraduates" OR "college students" |

---

## 5.3 Boolean Logic Operators

Developed by British mathematician George Boole (1815–1864), Boolean logic uses three primary operators:

```
Boolean Logic Venn Diagrams
       AND                   OR                   NOT
    [ A ( ) B ]          [ (A +++ B) ]        [ (A)   B ]
   Intersection             Union              Exclusion
(Narrows search)      (Broadens search)    (Eliminates terms)
```

1. **`AND` (Intersection):**
   * Retrieves documents that contain **both** keywords.
   * *Effect:* **Narrows** search results; increases Precision.
   * *Example:* `libraries AND "artificial intelligence"`
2. **`OR` (Union):**
   * Retrieves documents that contain **either** term or **both**.
   * *Effect:* **Broadens** search results; increases Recall.
   * *Example:* `adolescents OR teenagers OR youth`
3. **`NOT` / `AND NOT` (Exclusion):**
   * Excludes documents containing the specified term.
   * *Effect:* **Narrows** search results; risk of inadvertently removing relevant documents.
   * *Example:* `jaguar NOT car`

---

## 5.4 Advanced Search Operators & Syntax

* **Phrase Searching (`""`):** Forces words to appear in exact order adjacent to each other.
  * *Example:* `"digital reference service"`
* **Truncation (`*` or `$`):** Searches root stems with multiple endings.
  * *Example:* `librar*` retrieves *library, libraries, librarian, librarians, librarianship*.
* **Wildcards (`?` or `#`):** Replaces a single character within or at the end of a word for spelling variants.
  * *Example:* `wom?n` retrieves *woman* and *women*; `colo?r` retrieves *color* and *colour*.
* **Nesting Parentheses `()`:** Groups Boolean logic so `OR` expressions are evaluated before `AND` operators.
  * *Example:* `("information literacy" OR "digital literacy") AND (curriculum OR syllabus)`
* **Field Limiting:** Restricts search to designated metadata fields:
  * `TI` / Title: `TI("virtual reference")`
  * `AU` / Author: `AU("Cassell, K.")`
  * `SU` / Subject Descriptor: `SU("academic libraries")`

---

## 5.5 Precision vs. Recall Metrics & The Trade-Off

$$\text{Precision} = \frac{\text{Number of Relevant Documents Retrieved}}{\text{Total Number of Documents Retrieved}} \times 100\%$$

$$\text{Recall} = \frac{\text{Number of Relevant Documents Retrieved}}{\text{Total Number of Relevant Documents Existing in the Database}} \times 100\%$$

### The Inverse Relationship
In information retrieval, Precision and Recall exist in an inverse tension:

| Strategy Modification | Impact on Recall | Impact on Precision | Typical Consequence |
|:---|:---:|:---:|:---|
| Adding synonyms with `OR`, using truncation `*` | **Increases** | Decreases | High recall; yields many documents with increased noise. |
| Adding mandatory concepts with `AND`, field limiting (`TI`) | Decreases | **Increases** | High precision; yields highly relevant documents but misses borderline studies. |

---

## 💡 Key Exam Takeaways & Tips

> [!TIP]
> * You will likely be asked to construct a Boolean search string from a natural language case scenario. Always use parentheses `()` to nest `OR` terms!
> * Memorize the exact formulas for **Precision** and **Recall**.
> * Remember that `AND` narrows (increases precision), while `OR` expands (increases recall).
