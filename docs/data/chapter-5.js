// Chapter 5 Section A MCQ Quiz Data
window.IML302_CHAPTER = {
  "chapter": 5,
  "title": "Search Strategy & Information Retrieval",
  "shortTitle": "Search Strategy",
  "clo": "CLO1",
  "stats": {
    "mcqCount": 55
  },
  "topics": [
    "Concept, Definitions, Elements & Importance of Search Strategy",
    "Carter Alexander's Model (1936): Six Steps of Searching",
    "Methods in Search Strategy: Manual vs. Computer-Assisted Search",
    "Electronic Search Formulation, Boolean Logic, Advanced Operators & IR Metrics",
    "Bibliographic Searching Strategies & Katz's Reference Question Types"
  ],
  "sectionA": [
    {
      "number": 1,
      "topic": "Concept, Definitions, Elements & Importance of Search Strategy",
      "question": "What is the fundamental difference between an **unplanned search** and a **planned search** in reference work?",
      "options": {
        "A": "An unplanned search always uses subscribed databases, while a planned search uses only print books.",
        "B": "An unplanned search relies on luck by typing a few words and scanning the first page, whereas a planned search succeeds by design through systematic understanding, source selection, and evaluation.",
        "C": "An unplanned search is restricted to directional queries, while a planned search is only for PhD theses.",
        "D": "There is no practical difference because modern search engines rank all authoritative answers first."
      },
      "answer": "B",
      "explanation": "Unplanned relies on luck; planned succeeds by design through systematic understanding, source selection, and evaluation",
      "wrongExplanations": {
        "A": "Neither search type is locked to a single medium, as planned searches routinely use subscribed databases and unplanned searches often hit the web.",
        "C": "Unplanned searching occurs across all query levels, and planned searching is needed for everyday reference tasks as well as advanced research.",
        "D": "Search engines rank by relevance algorithms and SEO rather than guaranteed authority, so unsystematic queries still miss reliable sources."
      }
    },
    {
      "number": 2,
      "topic": "Concept, Definitions, Elements & Importance of Search Strategy",
      "question": "Why does information abundance in the digital era (such as hundreds of thousands of Google Scholar hits or millions of discovery records) make searching **harder rather than easier**?",
      "options": {
        "A": "Print encyclopaedias are no longer allowed in academic libraries.",
        "B": "Information overload, misinformation, and AI-generated content require a planned search strategy to act as a filter for accurate, authoritative answers.",
        "C": "Modern discovery systems prohibit the use of keywords.",
        "D": "Users are required to memorize Library of Congress call numbers before logging in."
      },
      "answer": "B",
      "explanation": "Information overload, misinformation, and AI-generated content make a strategy essential as a filter",
      "wrongExplanations": {
        "A": "Print encyclopaedias remain valued in academic libraries for authoritative background overviews and controlled entry points.",
        "C": "Modern discovery systems rely heavily on keyword queries alongside subject headings and filters rather than prohibiting them.",
        "D": "Library discovery systems allow keyword and subject searching without requiring users to memorize call numbers beforehand."
      }
    },
    {
      "number": 3,
      "topic": "Concept, Definitions, Elements & Importance of Search Strategy",
      "question": "Which pair of complementary definitions describes a **search strategy** in reference services?",
      "options": {
        "A": "A cataloguing rule and a shelf-labelling standard",
        "B": "A **process** for finding answers in the fastest, most efficient way, and a **comprehensive plan** for finding information",
        "C": "A commercial database licence and an inter-library loan receipt",
        "D": "A user survey and a circulation statistic"
      },
      "answer": "B",
      "explanation": "A process for fastest/most efficient answers AND a comprehensive plan for finding information",
      "wrongExplanations": {
        "A": "Cataloguing rules (like RDA) and shelf-labelling standards organize collection items rather than defining a reference search plan.",
        "C": "Database licences govern vendor access rights and ILL receipts track borrowed items, neither of which defines how a search is conducted.",
        "D": "User surveys gather feedback and circulation statistics count checkouts, serving evaluation rather than defining a search strategy."
      }
    },
    {
      "number": 4,
      "topic": "Concept, Definitions, Elements & Importance of Search Strategy",
      "question": "Which **THREE (3)** adjectives describe the essential character of a good search strategy?",
      "options": {
        "A": "Random, rigid, and automated",
        "B": "Deliberate, systematic, and flexible",
        "C": "Expensive, exhaustive, and slow",
        "D": "Secretive, linear, and unrepeatable"
      },
      "answer": "B",
      "explanation": "Chapter 5 characterizes an effective search strategy as deliberate (intentional), systematic (step-by-step), and flexible (adaptable when results fall short).",
      "wrongExplanations": {
        "A": "A good search strategy is intentional rather than random, and adaptable rather than rigid when initial results fall short.",
        "C": "Effective search strategies aim for speed and efficiency rather than being slow, and do not require costly or exhaustive sweeps for every query.",
        "D": "A strong search strategy is transparent, repeatable, and cyclic rather than secretive, linear, or unrepeatable."
      }
    },
    {
      "number": 5,
      "topic": "Concept, Definitions, Elements & Importance of Search Strategy",
      "question": "How does a **search strategy** differ from a **search technique** and a **search tool**?",
      "options": {
        "A": "A search strategy is the Boolean `AND` operator; a search technique is Google Scholar; a search tool is the reference interview.",
        "B": "A search strategy is the overall plan deciding which tools to use, in what order, and with which techniques; a search technique is a specific tactic inside a source (e.g., Boolean, truncation); a search tool is the source or system being searched (e.g., OPAC, database).",
        "C": "Search tool and search technique are synonyms for the reference librarian.",
        "D": "Search strategy applies only to manual books, whereas search technique applies only to digital catalogues."
      },
      "answer": "B",
      "explanation": "Strategy = overall plan; Technique = tactics inside a source like Boolean/truncation; Tool = source/system like OPAC/database",
      "wrongExplanations": {
        "A": "This reverses the concepts: `AND` is a search technique, Google Scholar is a search tool, and the reference interview clarifies the need.",
        "C": "A search tool is the system or source being searched, whereas a search technique is an operational tactic applied within that tool.",
        "D": "Both overall search strategies and specific search techniques apply across both print reference books and digital discovery systems."
      }
    },
    {
      "number": 6,
      "topic": "Concept, Definitions, Elements & Importance of Search Strategy",
      "question": "A student asks for *\"books on Malaysia,\"* but the reference interview reveals the student actually needs Malaysian tourism statistics for 2024. Which of the **six elements of a search strategy** does uncovering this real need represent?",
      "options": {
        "A": "Understanding organisation",
        "B": "Determining existence",
        "C": "Defining the information need",
        "D": "Retrieving the information"
      },
      "answer": "C",
      "explanation": "Clarifying what the patron truly needs—narrowing 'books on Malaysia' to '2024 Malaysian tourism statistics'—is Defining the information need.",
      "wrongExplanations": {
        "A": "Understanding organisation involves knowing how a source arranges its entries (e.g., alphabetically or chronologically), not uncovering the patron's true question.",
        "B": "Determining existence checks whether recorded data actually exists yet, rather than clarifying the patron's underlying topic.",
        "D": "Retrieving the information happens after the need is clarified and appropriate tools are selected and searched."
      }
    },
    {
      "number": 7,
      "topic": "Concept, Definitions, Elements & Importance of Search Strategy",
      "question": "Recognising early that very recent events, unpublished data, or confidential records have no published answer addresses which element of a search strategy?",
      "options": {
        "A": "Determining existence",
        "B": "Determining the form",
        "C": "Understanding organisation",
        "D": "Retrieving the information"
      },
      "answer": "A",
      "explanation": "Determining existence avoids wasted effort by recognizing upfront whether data is unpublished, confidential, or too recent to exist in print/databases.",
      "wrongExplanations": {
        "B": "Determining the form identifies which document type (e.g., statistical yearbook, journal article, or website) will hold the answer once it exists.",
        "C": "Understanding organisation focuses on how entries are indexed or sorted inside a source rather than whether the data exists at all.",
        "D": "Retrieving the information is the final extraction step after confirming the data exists and locating the right source."
      }
    },
    {
      "number": 8,
      "topic": "Concept, Definitions, Elements & Importance of Search Strategy",
      "question": "Knowing whether a source is arranged alphabetically (dictionaries), by call number (catalogues), chronologically (yearbooks), or by subject headings/descriptors (indexes and databases) corresponds to which element of a search strategy?",
      "options": {
        "A": "Determining existence",
        "B": "Understanding organisation",
        "C": "Determining location",
        "D": "Defining the information need"
      },
      "answer": "B",
      "explanation": "Understanding organisation means recognizing how tools arrange entries (alphabetically, by call number, chronologically, or by controlled subject descriptors).",
      "wrongExplanations": {
        "A": "Determining existence evaluates whether information has been published at all, not how entries are arranged inside a reference tool.",
        "C": "Determining location checks where the physical or digital copy resides (e.g., reference shelf or OPAC), not its internal entry order.",
        "D": "Defining the information need clarifies what the user actually wants to know before inspecting how individual sources are organized."
      }
    },
    {
      "number": 9,
      "topic": "Concept, Definitions, Elements & Importance of Search Strategy",
      "question": "Which reason for the **importance of a search strategy** ensures that a library's expensive subscription databases and reference collections are actually utilized rather than defaulting to free web searching every time?",
      "options": {
        "A": "User satisfaction",
        "B": "Optimal use of library resources",
        "C": "Information avoidance",
        "D": "Physical preservation"
      },
      "answer": "B",
      "explanation": "Optimal use of library resources ensures subscribed academic databases and curated reference tools are used instead of defaulting solely to unvetted web searches.",
      "wrongExplanations": {
        "A": "User satisfaction measures how well the patron's information need was met rather than specifically maximizing the return on subscribed collections.",
        "C": "Information avoidance is a cognitive bias where users evade unwelcome facts, not a positive goal promoting database usage.",
        "D": "Physical preservation protects fragile print items from damage rather than encouraging active use of subscription electronic databases."
      }
    },
    {
      "number": 10,
      "topic": "Concept, Definitions, Elements & Importance of Search Strategy",
      "question": "Which reason for the **importance of a search strategy** allows a librarian to explain how an answer was found, repeat the search later, and hand the query over to a colleague if necessary?",
      "options": {
        "A": "Professional accountability",
        "B": "Serendipitous browsability",
        "C": "Remote access",
        "D": "Citation chaining"
      },
      "answer": "A",
      "explanation": "Professional accountability means a structured strategy can be documented, explained to the patron, repeated, or handed over cleanly to another librarian.",
      "wrongExplanations": {
        "B": "Serendipitous browsability describes discovering unexpected adjacent items on shelves or lists, not documenting a search for handover.",
        "C": "Remote access enables off-campus login to digital resources rather than ensuring search transparency and repeatability.",
        "D": "Citation chaining tracks references backward or forward from a seed paper rather than serving as an accountability framework."
      }
    },
    {
      "number": 11,
      "topic": "Concept, Definitions, Elements & Importance of Search Strategy",
      "question": "In the Chapter 5 lecture slides, a well-known cartoon depicts a computer user declaring, *\"I'll decide what I'm better off not knowing!\"* What serious reference principle does this cartoon illustrate?",
      "options": {
        "A": "Patrons should never be asked clarifying questions.",
        "B": "Users bring blind spots and may ignore unexpected information (**information avoidance**); a systematic search strategy protects against selective bias while respecting the user's right to decide how much information they need.",
        "C": "Computers automatically delete irrelevant search results.",
        "D": "Librarians should hide controversial materials from undergraduate students."
      },
      "answer": "B",
      "explanation": "Information avoidance: systematic strategy protects against user blind spots/selective bias while respecting user limits via Step 1 clarification",
      "wrongExplanations": {
        "A": "Clarifying questions during the reference interview are essential to uncover real needs and protect against user blind spots.",
        "C": "Search systems retrieve matches based on query terms and algorithms rather than automatically deleting results users might dislike.",
        "D": "Library ethics uphold intellectual freedom and unbiased access rather than censoring or hiding controversial materials from students."
      }
    },
    {
      "number": 12,
      "topic": "Carter Alexander's Model (1936): Six Steps of Searching",
      "question": "Who proposed the classic **six-step model of searching** in **1936** that laid out the steps for conducting a manual search in a reference collection?",
      "options": {
        "A": "William A. Katz",
        "B": "George Boole",
        "C": "Carter Alexander",
        "D": "Samuel Swett Green"
      },
      "answer": "C",
      "explanation": "Carter Alexander proposed the classic six-step systematic search model in 1936 for conducting manual reference searches.",
      "wrongExplanations": {
        "A": "William A. Katz is known for classifying reference questions (directional, ready reference, specific-search, research), not the 1936 six-step search model.",
        "B": "George Boole (1815–1864) formulated Boolean algebra (`AND`, `OR`, `NOT`), not the 1936 six-step reference search model.",
        "D": "Samuel Swett Green pioneered reference service philosophy in 1876, decades before Carter Alexander's 1936 six-step model."
      }
    },
    {
      "number": 13,
      "topic": "Carter Alexander's Model (1936): Six Steps of Searching",
      "question": "What is the **most important structural feature** of Carter Alexander's six-step model?",
      "options": {
        "A": "It is strictly linear and stops forever after Step 5.",
        "B": "It is **cyclic**, meaning if Step 6 evaluation shows the answer is incomplete or unsatisfactory, the librarian loops back to earlier steps (such as Step 1) until the need is met or a referral is required.",
        "C": "It applies exclusively to printed card catalogues and cannot be used with databases or AI tools.",
        "D": "It begins with searching the materials before clarifying the question."
      },
      "answer": "B",
      "explanation": "Cyclic, not linear — Step 6 loops back to Step 1/earlier steps until need is met or referral is made",
      "wrongExplanations": {
        "A": "Alexander's model explicitly includes Step 6 evaluation that loops back to earlier steps rather than terminating linearly at Step 5.",
        "C": "Although originally framed for manual collections, the six-step cyclic logic applies directly to modern databases, discovery systems, and AI tools.",
        "D": "Step 1 must clarify the patron's question before materials are selected, located, and searched."
      }
    },
    {
      "number": 14,
      "topic": "Carter Alexander's Model (1936): Six Steps of Searching",
      "question": "What is the **correct sequence** of Carter Alexander's six steps of searching?",
      "options": {
        "A": "Select materials → Clarify question → Locate sources → Prioritise sources → Search materials → Evaluate and repeat",
        "B": "Clarify the question → Select the materials → Prioritise the sources identified → Locate the sources → Search the selected materials → Evaluate the process and repeat if necessary",
        "C": "Prioritise sources → Clarify question → Search materials → Select materials → Locate sources → Evaluate",
        "D": "Clarify the question → Locate sources → Search materials → Prioritise sources → Select materials → Repeat"
      },
      "answer": "B",
      "explanation": "Clarify → Select → Prioritise → Locate → Search → Evaluate and repeat",
      "wrongExplanations": {
        "A": "Materials cannot be selected before the librarian clarifies what the user actually needs in Step 1, nor located before being prioritised.",
        "C": "Prioritising sources requires first clarifying the question and selecting candidate materials rather than ranking unknown sources upfront.",
        "D": "Searching materials cannot occur before sources are selected, prioritised, and located, nor does it precede material selection."
      }
    },
    {
      "number": 15,
      "topic": "Carter Alexander's Model (1936): Six Steps of Searching",
      "question": "During **Step 1 (Clarifying the Question)**, why must the librarian identify *\"Which discipline?\"* first?",
      "options": {
        "A": "Because librarians are only allowed to answer questions from one faculty per day.",
        "B": "Because the same word can have completely different meanings across domains—such as *\"virus\"* in medicine vs. computer science, or *\"mercury\"* as a chemical element, planet, or Roman god.",
        "C": "Because discipline determines whether the library charges a fine.",
        "D": "Because all disciplines share identical controlled vocabularies."
      },
      "answer": "B",
      "explanation": "Polysemy/domain disambiguation, e.g., *virus* in medicine vs. CS; *mercury* as element, planet, or Roman god",
      "wrongExplanations": {
        "A": "Reference librarians assist patrons across all faculties and subjects rather than enforcing a one-faculty-per-day limit.",
        "C": "Identifying the subject discipline disambiguates terminology and guides source selection rather than determining library fine rates.",
        "D": "Each discipline uses specialized controlled vocabularies (e.g., MeSH in medicine vs. ERIC in education) rather than a single universal list."
      }
    },
    {
      "number": 16,
      "topic": "Carter Alexander's Model (1936): Six Steps of Searching",
      "question": "If a topic raised during **Step 1 (Clarifying the Question)** is unfamiliar to the librarian, what should the librarian consult first to gain background knowledge, correct terminology, and related concepts?",
      "options": {
        "A": "A citation index such as Web of Science",
        "B": "A dictionary or encyclopaedia (e.g., a subject dictionary, *Kamus Dewan*, or *The Encyclopedia of Malaysia*)",
        "C": "An inter-library loan request form",
        "D": "A shelf-reading log"
      },
      "answer": "B",
      "explanation": "Dictionary or encyclopaedia, e.g., subject dictionary, *Kamus Dewan*, *The Encyclopedia of Malaysia*",
      "wrongExplanations": {
        "A": "A citation index like Web of Science tracks scholarly articles and citations rather than providing quick introductory definitions of unfamiliar terms.",
        "C": "An inter-library loan form requests items from external libraries rather than supplying quick background terminology.",
        "D": "A shelf-reading log tracks inventory order on library shelves rather than explaining unfamiliar subject concepts."
      }
    },
    {
      "number": 17,
      "topic": "Carter Alexander's Model (1936): Six Steps of Searching",
      "question": "A patron asks for *\"the current Malaysian population\"* versus *\"population trends since Merdeka.\"* Which clarification aspect of **Step 1** distinguishes these two requests?",
      "options": {
        "A": "Format preference",
        "B": "Current or retrospective",
        "C": "Familiarity with the topic",
        "D": "Subject heading tree structure"
      },
      "answer": "B",
      "explanation": "Distinguishing between today's figure and historical trends since Merdeka clarifies the time dimension: Current or retrospective.",
      "wrongExplanations": {
        "A": "Format preference asks whether the patron wants print, PDF, or video rather than comparing current figures against historical trends.",
        "C": "Familiarity with the topic assesses how technical or introductory the source should be, not the time span of the data.",
        "D": "Subject heading tree structures belong to controlled vocabulary browsing (such as MeSH), not clarifying current versus retrospective time scope."
      }
    },
    {
      "number": 18,
      "topic": "Carter Alexander's Model (1936): Six Steps of Searching",
      "question": "Why does **time needed** in Step 1 directly influence the search strategy?",
      "options": {
        "A": "A user needing an answer in ten minutes must rely on sources immediately available locally, whereas a user with a two-week deadline can wait for an inter-library loan (ILL) or document delivery request.",
        "B": "Users with short deadlines must always perform backward citation chaining.",
        "C": "Users with two-week deadlines are restricted to directional signage.",
        "D": "Time needed only affects manual searches, not computer-assisted searches."
      },
      "answer": "A",
      "explanation": "10 minutes = local shelf/immediate sources; 2 weeks = ILL or document delivery possible",
      "wrongExplanations": {
        "B": "Backward citation chaining is a deep scholarly method for tracing older literature, not a requirement imposed by tight ten-minute deadlines.",
        "C": "Directional signage helps users navigate physical library spaces and has no connection to two-week research timelines.",
        "D": "User deadlines govern source choice in both manual and computer-assisted searches, such as deciding whether ILL delivery is feasible."
      }
    },
    {
      "number": 19,
      "topic": "Carter Alexander's Model (1936): Six Steps of Searching",
      "question": "During **Step 2 (Selecting the Materials)**, why would a librarian search online databases such as **Scopus**, **Web of Science**, or **LISTA** for a query on *\"agentic AI in libraries\"* rather than starting with a printed encyclopaedia or LCSH?",
      "options": {
        "A": "Because printed encyclopaedias never cover library science.",
        "B": "Because emerging topics are too new to appear in standard reference books or authorised subject heading lists, whereas journal databases are updated far more frequently.",
        "C": "Because Scopus only indexes directional questions.",
        "D": "Because LCSH is strictly for medical terminology."
      },
      "answer": "B",
      "explanation": "Emerging topics are too new for standard reference books or subject headings; journal databases update far more frequently",
      "wrongExplanations": {
        "A": "Printed encyclopaedias such as the *Encyclopedia of Library and Information Sciences* do cover library science, though they lag behind cutting-edge topics.",
        "C": "Scopus indexes peer-reviewed academic journals, conference papers, and books across disciplines rather than directional library questions.",
        "D": "LCSH (Library of Congress Subject Headings) is a general multidisciplinary list covering all fields, whereas MeSH is the medical vocabulary."
      }
    },
    {
      "number": 20,
      "topic": "Carter Alexander's Model (1936): Six Steps of Searching",
      "question": "Which factor does **NOT** belong to **Step 2 (Selecting the Materials)**?",
      "options": {
        "A": "Determining whether the term is established enough for standard reference books",
        "B": "Consulting a subject heading list (such as LCSH or Sears List)",
        "C": "Asking the user *\"Does this completely answer your question?\"* after delivering results",
        "D": "Drawing on the librarian's knowledge of the reference collection, its arrangement, strengths, and limitations"
      },
      "answer": "C",
      "explanation": "*\"Does this completely answer your question?\"* is Step 6 evaluation, not Step 2 material selection",
      "wrongExplanations": {
        "A": "Judging whether a topic is established enough for encyclopaedias or textbooks is a core decision in Step 2 material selection.",
        "B": "Checking subject heading lists like LCSH or Sears List helps identify formal descriptors and appropriate tools during Step 2.",
        "D": "Relying on knowledge of the reference collection's scope, arrangement, and limits is essential when selecting candidate materials in Step 2."
      }
    },
    {
      "number": 21,
      "topic": "Carter Alexander's Model (1936): Six Steps of Searching",
      "question": "In **Step 3 (Prioritising the Sources Identified)**, which **TWO (2)** factors guide the librarian in ordering sources by likelihood of success?",
      "options": {
        "A": "Cost of the database and publisher country",
        "B": "The **level of detail desired** and the **level of understanding shown by the user**",
        "C": "Shelf height and publication colour",
        "D": "Alphabetical title order and number of authors"
      },
      "answer": "B",
      "explanation": "Level of detail desired and level of understanding shown by the user",
      "wrongExplanations": {
        "A": "Database subscription costs and publisher nationality do not determine which source best fits a patron's comprehension level and required depth.",
        "C": "Physical shelf height and book binding colour are irrelevant to information quality or suitability for the user's need.",
        "D": "Alphabetical titles and author counts do not measure whether a source matches the patron's background knowledge and depth requirements."
      }
    },
    {
      "number": 22,
      "topic": "Carter Alexander's Model (1936): Six Steps of Searching",
      "question": "A member of the public (layperson) asks about diabetes. Applying **Step 3 (Prioritising the Sources Identified)**, which source should the librarian prioritise **first**?",
      "options": {
        "A": "Technical clinical trial datasets in PubMed",
        "B": "A reliable consumer health portal such as **MyHEALTH** (Ministry of Health Malaysia) or an up-to-date general encyclopaedia using plain language",
        "C": "A doctoral thesis in pharmacology",
        "D": "A printed chemical abstracts index from 1975"
      },
      "answer": "B",
      "explanation": "Consumer health portal like MyHEALTH or general encyclopaedia using plain language, rather than technical PubMed",
      "wrongExplanations": {
        "A": "Technical clinical trial datasets in PubMed assume specialist biomedical knowledge and would overwhelm a layperson needing basic understanding.",
        "C": "A doctoral thesis in pharmacology is highly specialized research literature unsuitable as a first source for a general member of the public.",
        "D": "A 1975 printed chemical abstracts index is both outdated for current health guidance and far too technical for a layperson."
      }
    },
    {
      "number": 23,
      "topic": "Carter Alexander's Model (1936): Six Steps of Searching",
      "question": "Which **THREE (3)** questions define **Step 4 (Locating the Sources)**?",
      "options": {
        "A": "Are they peer-reviewed? Are they cited? Are they open access?",
        "B": "Are they in the reference area? Are they held by the library (via OPAC/discovery)? Is it necessary to contact another location or refer the user elsewhere (e.g., another UiTM branch, ILL, PNM, Arkib Negara Malaysia, or DOSM)?",
        "C": "What is the precision score? What is the recall score? Which Boolean operator is best?",
        "D": "Is the term a Broader Term? Is it a Narrower Term? Is it a Related Term?"
      },
      "answer": "B",
      "explanation": "In reference area? Held by library via OPAC/discovery? Need to contact another location/branch/ILL/external agency like PNM, Arkib Negara, DOSM?",
      "wrongExplanations": {
        "A": "Evaluating peer review, citation counts, and open-access status concerns source quality assessment rather than physically or digitally locating items.",
        "C": "Precision, recall, and Boolean operators measure search query performance rather than checking where a source is held.",
        "D": "Broader, Narrower, and Related Terms belong to thesaurus syndetic structures used in general-to-specific searching, not Step 4 location checks."
      }
    },
    {
      "number": 24,
      "topic": "Carter Alexander's Model (1936): Six Steps of Searching",
      "question": "What key practical insight is highlighted under **Step 4 (Locating the Sources)**?",
      "options": {
        "A": "Only electronic sources count as located sources.",
        "B": "A perfect source that is unavailable for two weeks may be less useful than a good source sitting on the shelf today.",
        "C": "Librarians should never refer users to external agencies like DOSM or PNM.",
        "D": "Locating sources always precedes clarifying the question."
      },
      "answer": "B",
      "explanation": "A perfect source unavailable for two weeks may be less useful than a good source on the shelf today",
      "wrongExplanations": {
        "A": "Located sources include both physical shelf items in the reference area and electronic resources accessible via OPAC or databases.",
        "C": "Step 4 explicitly includes referring users to external agencies like DOSM, PNM, or Arkib Negara Malaysia when local holdings are insufficient.",
        "D": "In Alexander's sequence, clarifying the question (Step 1), selecting (Step 2), and prioritising (Step 3) all precede locating sources (Step 4)."
      }
    },
    {
      "number": 25,
      "topic": "Carter Alexander's Model (1936): Six Steps of Searching",
      "question": "What makes **Step 5 (Searching the Selected Materials)** an **evaluative** rather than purely mechanical process?",
      "options": {
        "A": "The librarian continuously judges suitability against the user's need (e.g., not too technical, too basic, or too old) and knows when to stop searching a source and move on.",
        "B": "The librarian reads every page of every book from cover to cover regardless of relevance.",
        "C": "The librarian only counts the number of keywords typed.",
        "D": "The librarian delegates evaluation to an automated chatbot without checking."
      },
      "answer": "A",
      "explanation": "Continuously judges suitability for the user's need and knows when to stop searching a source",
      "wrongExplanations": {
        "B": "Reading every page cover to cover is inefficient and unselective, contradicting the targeted evaluation required in Step 5.",
        "C": "Merely counting typed keywords ignores whether retrieved passages actually match the user's comprehension level, currency, and depth needs.",
        "D": "Automated chatbots cannot replace the librarian's professional judgment in verifying suitability and authority against the patron's need."
      }
    },
    {
      "number": 26,
      "topic": "Carter Alexander's Model (1936): Six Steps of Searching",
      "question": "In **Step 6 (Evaluating the Process and Repeating if Necessary)**, which of the following is **NOT** one of the four possible next actions?",
      "options": {
        "A": "Accepting the answer after confirming with the user",
        "B": "Asking for further clarification and looping back to Step 1",
        "C": "Asking for more time for complex questions or referring the user elsewhere",
        "D": "Discarding the user's request without explanation if the first query returns zero hits"
      },
      "answer": "D",
      "explanation": "Never discard without explanation; the 4 actions are accept, ask for clarification/loop back, ask for more time, or refer",
      "wrongExplanations": {
        "A": "Accepting the answer after confirming satisfaction with the user is one of the four legitimate outcomes of Step 6 evaluation.",
        "B": "Asking for further clarification and looping back to Step 1 is a core cyclic action when initial results fall short.",
        "C": "Requesting more time for complex queries or referring the user to another specialist/agency are valid Step 6 options."
      }
    },
    {
      "number": 27,
      "topic": "Methods in Search Strategy: Manual vs. Computer-Assisted Search",
      "question": "Which access points are used to enter a printed reference source during a **manual search**?",
      "options": {
        "A": "Truncation symbols (`*`) and field tags (`TI`)",
        "B": "Alphabetical arrangement, table of contents, index, cross-references (*\"see\"* and *\"see also\"*), and shelf classification arrangement",
        "C": "Single-box discovery APIs and citation-tracking graphs",
        "D": "Generative AI prompts and browser cookies"
      },
      "answer": "B",
      "explanation": "Alphabetical arrangement, TOC, index, *\"see\"/\"see also\"* cross-references, shelf classification",
      "wrongExplanations": {
        "A": "Truncation symbols (`*`) and field tags (`TI`) are computer-assisted database syntax rather than print book access points.",
        "C": "Single-box discovery APIs and citation-tracking graphs are digital retrieval features unavailable inside printed reference volumes.",
        "D": "Generative AI prompts and browser cookies belong to web and AI interfaces, not manual print reference searching."
      }
    },
    {
      "number": 28,
      "topic": "Methods in Search Strategy: Manual vs. Computer-Assisted Search",
      "question": "Which advantage of **manual search** occurs when seeing related entries side by side or browsing the shelf around a known call number reveals useful books that a keyword search might miss?",
      "options": {
        "A": "Currency",
        "B": "Remote 24/7 access",
        "C": "Browsability and serendipitous discovery",
        "D": "Full-text keyword indexing"
      },
      "answer": "C",
      "explanation": "Browsability and serendipitous discovery happen when scanning adjacent print entries or nearby call numbers on a shelf reveals relevant items a keyword search missed.",
      "wrongExplanations": {
        "A": "Currency is typically a limitation of print manual searches because printed volumes update much more slowly than online databases.",
        "B": "Remote 24/7 access is an advantage of computer-assisted online resources, whereas print volumes require physical library presence.",
        "D": "Full-text keyword indexing is a feature of digital databases, whereas manual print sources rely on selective human-created indexes."
      }
    },
    {
      "number": 29,
      "topic": "Methods in Search Strategy: Manual vs. Computer-Assisted Search",
      "question": "Why does **manual search** remain essential for accessing older Malaysian government reports, state gazettes, or local histories?",
      "options": {
        "A": "Because many historical, local, and grey materials exist only in print and have not been digitised.",
        "B": "Because manual search updates daily without human effort.",
        "C": "Because manual search allows unlimited simultaneous users on a single printed volume.",
        "D": "Because printed gazettes support Boolean `AND` queries natively."
      },
      "answer": "A",
      "explanation": "Many historical, local, and grey materials exist only in print and are undigitised",
      "wrongExplanations": {
        "B": "Printed materials remain static after publication and cannot update automatically without human revisions and new editions.",
        "C": "A single physical volume can only be consulted by one reader at a time, unlike multi-user digital platforms.",
        "D": "Printed gazettes rely on tables of contents and manual indexes rather than supporting automated Boolean `AND` query execution."
      }
    },
    {
      "number": 30,
      "topic": "Methods in Search Strategy: Manual vs. Computer-Assisted Search",
      "question": "Which of the following is a **limitation** of **manual search**?",
      "options": {
        "A": "Dependence on internet connectivity and subscription licences",
        "B": "Limited access points (searchable only via headings chosen by the indexer, not every word in the text) and slow currency in fast-moving fields",
        "C": "Lack of edited, authoritative context",
        "D": "Overwhelming results in the hundreds of thousands"
      },
      "answer": "B",
      "explanation": "Limited access points — only indexer headings, not full text — and slow currency in fast-moving fields",
      "wrongExplanations": {
        "A": "Dependence on internet connectivity and licensing is a limitation of computer-assisted searches, whereas print sources work offline once owned.",
        "C": "Printed reference sources typically offer strong edited, authoritative context, whereas isolated digital snippets can cause context loss.",
        "D": "Overwhelming hit counts in the hundreds of thousands characterize unrefined online searches rather than manual print lookups."
      }
    },
    {
      "number": 31,
      "topic": "Methods in Search Strategy: Manual vs. Computer-Assisted Search",
      "question": "Which type of computer-assisted search tool allows a user to search the library catalogue together with subscribed e-journals and e-books through a **single search box**?",
      "options": {
        "A": "Printed card catalogue",
        "B": "Library discovery system",
        "C": "Sears List of Subject Headings",
        "D": "Printed yearbook"
      },
      "answer": "B",
      "explanation": "A Library Discovery System provides a single search box across the OPAC, subscribed e-journals, e-books, and institutional repositories simultaneously.",
      "wrongExplanations": {
        "A": "A printed card catalogue only lists physical holdings drawer by drawer and cannot search e-journals or digital full text.",
        "C": "The Sears List of Subject Headings is a controlled vocabulary tool for small libraries rather than a unified search platform.",
        "D": "A printed yearbook compiles annual statistics and events in a single volume rather than searching across library collections."
      }
    },
    {
      "number": 32,
      "topic": "Methods in Search Strategy: Manual vs. Computer-Assisted Search",
      "question": "Which Malaysian database is specifically cited in Chapter 5 alongside **Scopus** and **Web of Science** as a bibliographic and citation database?",
      "options": {
        "A": "MyHEALTH",
        "B": "MyCite (Malaysian Citation Index)",
        "C": "Kamus Dewan",
        "D": "Arkib Negara Portal"
      },
      "answer": "B",
      "explanation": "MyCite (Malaysian Citation Index) is Malaysia's national citation and bibliographic index cited alongside Scopus and Web of Science.",
      "wrongExplanations": {
        "A": "MyHEALTH is a Ministry of Health Malaysia consumer health portal rather than an academic bibliographic and citation database.",
        "C": "Kamus Dewan is an authoritative Malay-language dictionary published by DBP, not a scholarly citation index.",
        "D": "Arkib Negara Portal provides access to national archival records rather than serving as a scholarly citation index like Scopus."
      }
    },
    {
      "number": 33,
      "topic": "Methods in Search Strategy: Manual vs. Computer-Assisted Search",
      "question": "Which platform is an example of an **institutional repository** providing open access to theses, dissertations, and staff publications?",
      "options": {
        "A": "Emerald Insight",
        "B": "UiTM Institutional Repository (IR)",
        "C": "MeSH",
        "D": "EBSCOhost"
      },
      "answer": "B",
      "explanation": "The UiTM Institutional Repository (IR) is an open-access institutional repository preserving UiTM theses, dissertations, and staff research.",
      "wrongExplanations": {
        "A": "Emerald Insight is a commercial subscription publisher database rather than a university's open-access institutional repository.",
        "C": "MeSH (Medical Subject Headings) is a controlled medical vocabulary used by PubMed rather than a document repository.",
        "D": "EBSCOhost is a commercial aggregator platform hosting subscribed databases rather than an open-access institutional repository."
      }
    },
    {
      "number": 34,
      "topic": "Methods in Search Strategy: Manual vs. Computer-Assisted Search",
      "question": "What is the major **risk** highlighted when using **AI-assisted search tools** (such as generative AI chatbots) in computer-assisted searching?",
      "options": {
        "A": "They cannot suggest keywords or summarise literature.",
        "B": "They can produce inaccurate or **fabricated references**, so outputs must always be verified against authoritative sources.",
        "C": "They only search printed card catalogues.",
        "D": "They guarantee 100% precision and 100% recall automatically."
      },
      "answer": "B",
      "explanation": "Can produce inaccurate or fabricated references; must verify against authoritative sources",
      "wrongExplanations": {
        "A": "Generative AI tools can readily suggest keywords and summarize text, though their factual accuracy and citations still require checking.",
        "C": "AI-assisted tools operate on digital language models and web/electronic data rather than searching physical card catalogues.",
        "D": "AI tools neither calculate nor guarantee 100% precision and recall, and frequently fabricate citations or omit key authoritative works."
      }
    },
    {
      "number": 35,
      "topic": "Methods in Search Strategy: Manual vs. Computer-Assisted Search",
      "question": "Which limitation of **computer-assisted search** occurs when retrieving isolated records or snippets causes users to miss the broader conceptual overview of a topic?",
      "options": {
        "A": "Physical presence requirement",
        "B": "Loss of context",
        "C": "Fixed publication currency",
        "D": "Single-user physical bottleneck"
      },
      "answer": "B",
      "explanation": "Loss of context happens in computer-assisted searches when users pull isolated keyword snippets without grasping the broader disciplinary framework.",
      "wrongExplanations": {
        "A": "Physical presence requirement is a limitation of print manual sources, whereas computer-assisted tools support remote access.",
        "C": "Fixed publication currency limits printed books, whereas online databases and web platforms are continuously updated.",
        "D": "Single-user physical bottlenecks occur with unique print copies on a shelf, not with digital databases."
      }
    },
    {
      "number": 36,
      "topic": "Electronic Search Formulation, Boolean Logic, Advanced Operators & IR Metrics",
      "question": "In the Information Retrieval (IR) process, why must a patron's natural language question be translated during **query formulation**?",
      "options": {
        "A": "Because databases operate on formal indexing languages, controlled vocabularies, and Boolean mathematical logic rather than conversational prose.",
        "B": "Because patrons are prohibited from speaking at the reference desk.",
        "C": "Because search engines only accept Roman numerals.",
        "D": "Because stop words must be repeated three times in every query."
      },
      "answer": "A",
      "explanation": "Databases operate on formal indexing languages, controlled vocabularies, and Boolean logic, not natural language prose",
      "wrongExplanations": {
        "B": "Reference interviews actively encourage patrons to speak and explain their questions in natural language before translation.",
        "C": "Search engines and bibliographic databases process words, symbols, and controlled terms rather than requiring Roman numerals.",
        "D": "Stop words are non-topical functional words that are discarded during concept breakdown, not repeated."
      }
    },
    {
      "number": 37,
      "topic": "Electronic Search Formulation, Boolean Logic, Advanced Operators & IR Metrics",
      "question": "Which words are **stop words** that should be discarded during **Step 1 (Concept Breakdown)** of search strategy formulation?",
      "options": {
        "A": "*social, media, addiction*",
        "B": "*the, in, of, on, what, how*",
        "C": "*academic, performance, GPA*",
        "D": "*university, students, undergraduates*"
      },
      "answer": "B",
      "explanation": "Common functional words like 'the, in, of, on, what, how' carry no topical search value and are discarded as stop words during Concept Breakdown.",
      "wrongExplanations": {
        "A": "*Social*, *media*, and *addiction* are core topical terms representing Concept 1 that must be retained in the search query.",
        "C": "*Academic*, *performance*, and *GPA* are substantive outcome terms representing Concept 2 rather than meaningless stop words.",
        "D": "*University*, *students*, and *undergraduates* define the target population (Concept 3) and are essential search terms."
      }
    },
    {
      "number": 38,
      "topic": "Electronic Search Formulation, Boolean Logic, Advanced Operators & IR Metrics",
      "question": "Who developed the mathematical **Boolean logic** (`AND`, `OR`, `NOT`) that underpins modern database searching?",
      "options": {
        "A": "Carter Alexander (1880–1941)",
        "B": "George Boole (1815–1864)",
        "C": "William A. Katz (1924–2004)",
        "D": "Samuel Swett Green (1837–1918)"
      },
      "answer": "B",
      "explanation": "English mathematician George Boole (1815–1864) developed Boolean algebra, whose AND, OR, and NOT operators govern modern database search logic.",
      "wrongExplanations": {
        "A": "Carter Alexander proposed the six-step reference search model in 1936 rather than inventing Boolean algebra.",
        "C": "William A. Katz authored *Introduction to Reference Work* and classified reference questions, rather than developing Boolean logic.",
        "D": "Samuel Swett Green pioneered modern reference librarianship in 1876 rather than formulating Boolean mathematical logic."
      }
    },
    {
      "number": 39,
      "topic": "Electronic Search Formulation, Boolean Logic, Advanced Operators & IR Metrics",
      "question": "Which Boolean operator performs **intersection**—retrieving documents containing **both** keywords, **narrowing** the search, and increasing **Precision**?",
      "options": {
        "A": "`OR`",
        "B": "`AND`",
        "C": "`NOT`",
        "D": "`*`"
      },
      "answer": "B",
      "explanation": "Boolean AND performs set intersection, requiring all joined terms to appear, which narrows the result set and increases Precision.",
      "wrongExplanations": {
        "A": "`OR` performs set union rather than intersection, broadening the search and increasing Recall instead of Precision.",
        "C": "`NOT` performs set exclusion to eliminate unwanted terms rather than requiring both terms to be present.",
        "D": "`*` is a truncation operator for matching multiple word endings on a root stem, not a Boolean intersection operator."
      }
    },
    {
      "number": 40,
      "topic": "Electronic Search Formulation, Boolean Logic, Advanced Operators & IR Metrics",
      "question": "Which Boolean operator performs **union**—retrieving documents containing **either** term or **both**, **broadening** the search, and increasing **Recall**?",
      "options": {
        "A": "`AND`",
        "B": "`NOT`",
        "C": "`OR`",
        "D": "`TI()`"
      },
      "answer": "C",
      "explanation": "Boolean OR performs set union, retrieving records containing any of the linked synonyms, which broadens the search and increases Recall.",
      "wrongExplanations": {
        "A": "`AND` performs set intersection, narrowing the search to documents with all terms and increasing Precision rather than Recall.",
        "B": "`NOT` excludes specified terms from the result set rather than forming a union that broadens coverage.",
        "D": "`TI()` is a field-limiting command restricting matches to the title field rather than a Boolean union operator."
      }
    },
    {
      "number": 41,
      "topic": "Electronic Search Formulation, Boolean Logic, Advanced Operators & IR Metrics",
      "question": "Why must the Boolean **`NOT` / `AND NOT`** operator (such as `jaguar NOT car`) be used with caution?",
      "options": {
        "A": "It automatically switches the database to manual search mode.",
        "B": "It risks inadvertently eliminating relevant documents (for example, an article comparing a jungle jaguar's speed to a Jaguar car).",
        "C": "It broadens search results infinitely.",
        "D": "It replaces parentheses in nested queries."
      },
      "answer": "B",
      "explanation": "Risk of inadvertently removing relevant documents that happen to mention the excluded term",
      "wrongExplanations": {
        "A": "Using `NOT` remains a computer-assisted Boolean operation and does not switch a database into manual mode.",
        "C": "`NOT` narrows results by excluding records containing the negated term rather than broadening results infinitely.",
        "D": "`NOT` is an exclusion operator that serves a completely different function from grouping parentheses `()`."
      }
    },
    {
      "number": 42,
      "topic": "Electronic Search Formulation, Boolean Logic, Advanced Operators & IR Metrics",
      "question": "What will the **truncation** query `librar*` retrieve in a supporting database?",
      "options": {
        "A": "Only the exact singular word *library*",
        "B": "Words sharing the root stem *librar* with multiple endings, such as *library, libraries, librarian, librarians,* and *librarianship*",
        "C": "Only books located in the reference area",
        "D": "Single-character variations such as *labrar*"
      },
      "answer": "B",
      "explanation": "Root stem words: *library, libraries, librarian, librarians, librarianship*",
      "wrongExplanations": {
        "A": "Without truncation, searching *library* retrieves only that word, whereas `librar*` expands to all suffixes sharing the stem.",
        "C": "Truncation matches word-stem variations in database records regardless of whether physical copies sit in the reference area.",
        "D": "Internal single-character substitutions like *labrar* require a wildcard (`?` or `#`), not right-hand truncation (`*`)."
      }
    },
    {
      "number": 43,
      "topic": "Electronic Search Formulation, Boolean Logic, Advanced Operators & IR Metrics",
      "question": "Which search operator replaces a **single character** within or at the end of a word to capture spelling variants such as `wom?n` (*woman/women*) or `colo?r` (*color/colour*)?",
      "options": {
        "A": "Phrase searching (`\"\"`)",
        "B": "Wildcard (`?` or `#`)",
        "C": "Nesting parentheses (`()`)",
        "D": "Field tag (`AU`)"
      },
      "answer": "B",
      "explanation": "A Wildcard (? or #) substitutes for a single character inside or at the end of a word to catch spelling variations like wom?n or colo?r.",
      "wrongExplanations": {
        "A": "Phrase searching (`\"\"`) requires multiple words to appear adjacent in exact order rather than substituting single characters inside a word.",
        "C": "Nesting parentheses (`()`) control Boolean evaluation order rather than acting as character-level spelling substitutes.",
        "D": "Field tag `AU` limits searches to the author metadata field rather than matching internal spelling variants."
      }
    },
    {
      "number": 44,
      "topic": "Electronic Search Formulation, Boolean Logic, Advanced Operators & IR Metrics",
      "question": "Why are **nesting parentheses `()`** essential in the query `(\"information literacy\" OR \"digital literacy\") AND (curriculum OR syllabus)`?",
      "options": {
        "A": "To turn off Boolean logic in Google Scholar",
        "B": "To group `OR` synonym sets so they are evaluated before the `AND` operator combines the concepts",
        "C": "To restrict the search strictly to author names",
        "D": "To exclude both *curriculum* and *syllabus*"
      },
      "answer": "B",
      "explanation": "Parentheses () enforce order of operations so OR synonym groups are resolved before AND combines the distinct concepts.",
      "wrongExplanations": {
        "A": "Parentheses enforce Boolean operator precedence inside database and discovery queries rather than turning Boolean logic off.",
        "C": "Restricting searches to author names requires field tags like `AU()`, whereas parentheses group logical clauses.",
        "D": "Parentheses group `curriculum OR syllabus` as required alternatives rather than excluding them like the `NOT` operator."
      }
    },
    {
      "number": 45,
      "topic": "Electronic Search Formulation, Boolean Logic, Advanced Operators & IR Metrics",
      "question": "Which **field limiting** command restricts a search specifically to the **Subject Descriptor** field?",
      "options": {
        "A": "`TI(\"academic libraries\")`",
        "B": "`AU(\"academic libraries\")`",
        "C": "`SU(\"academic libraries\")`",
        "D": "`\"academic libraries\"*`"
      },
      "answer": "C",
      "explanation": "SU stands for Subject Descriptor field limiting (whereas TI is Title, AU is Author, and AB is Abstract).",
      "wrongExplanations": {
        "A": "`TI(\"academic libraries\")` restricts the search to the Title field rather than Subject Descriptors.",
        "B": "`AU(\"academic libraries\")` restricts the search to the Author field rather than Subject Descriptors.",
        "D": "`\"academic libraries\"*` combines phrase quotes with truncation syntax rather than applying a Subject Descriptor field tag."
      }
    },
    {
      "number": 46,
      "topic": "Electronic Search Formulation, Boolean Logic, Advanced Operators & IR Metrics",
      "question": "What is the exact formula for **Precision** in Information Retrieval?",
      "options": {
        "A": "$\\frac{\\text{Total Number of Documents Retrieved}}{\\text{Number of Relevant Documents Retrieved}} \\times 100\\%$",
        "B": "$\\frac{\\text{Number of Relevant Documents Retrieved}}{\\text{Total Number of Documents Retrieved}} \\times 100\\%$",
        "C": "$\\frac{\\text{Number of Relevant Documents Retrieved}}{\\text{Total Number of Relevant Documents Existing in the Database}} \\times 100\\%$",
        "D": "$\\frac{\\text{Total Relevant Documents in Database}}{\\text{Total Documents in Database}} \\times 100\\%$"
      },
      "answer": "B",
      "explanation": "$\\frac{\\text{Number of Relevant Documents Retrieved}}{\\text{Total Number of Documents Retrieved}} \\times 100\\%$",
      "wrongExplanations": {
        "A": "This inverts the Precision ratio by putting total retrieved documents in the numerator, which can produce values above 100%.",
        "C": "Dividing relevant documents retrieved by total relevant documents existing in the database defines **Recall**, not Precision.",
        "D": "Comparing total relevant items in the database against the entire database measures collection proportion, not search Precision."
      }
    },
    {
      "number": 47,
      "topic": "Electronic Search Formulation, Boolean Logic, Advanced Operators & IR Metrics",
      "question": "A database contains **200** relevant articles on digital reference. A librarian's search retrieves **50** articles in total, of which **40** are relevant. What are the **Precision** and **Recall** of this search?",
      "options": {
        "A": "Precision = 20%, Recall = 80%",
        "B": "Precision = 80%, Recall = 20%",
        "C": "Precision = 40%, Recall = 50%",
        "D": "Precision = 80%, Recall = 25%"
      },
      "answer": "B",
      "explanation": "Precision = $40/50 \\times 100\\% = 80\\%$; Recall = $40/200 \\times 100\\% = 20\\%$",
      "wrongExplanations": {
        "A": "This swaps the two metrics: Precision is $40/50 = 80\\%$, whereas Recall is $40/200 = 20\\%$.",
        "C": "This miscalculates using raw counts ($40$ and $50$) instead of computing the ratios $40/50 = 80\\%$ and $40/200 = 20\\%$.",
        "D": "Recall divides $40$ relevant retrieved by $200$ total relevant in the database ($20\\%$), not by $160$ ($25\\%$)."
      }
    },
    {
      "number": 48,
      "topic": "Electronic Search Formulation, Boolean Logic, Advanced Operators & IR Metrics",
      "question": "How do adding synonyms with **`OR`** and applying **truncation (`*`)** affect the inverse trade-off between Recall and Precision?",
      "options": {
        "A": "Decreases Recall and increases Precision",
        "B": "**Increases Recall** and typically **decreases Precision** (more documents retrieved, higher noise)",
        "C": "Increases both Precision and Recall to 100%",
        "D": "Has no effect on either Precision or Recall"
      },
      "answer": "B",
      "explanation": "Increases Recall, decreases Precision — yields more documents with higher noise",
      "wrongExplanations": {
        "A": "Expanding terms with `OR` and `*` broadens retrieval, which raises Recall and lowers Precision—the exact opposite effect.",
        "C": "Precision and Recall stand in an inverse trade-off, so broadening a query generally lowers Precision while increasing Recall.",
        "D": "Adding `OR` synonyms and truncation directly alters retrieval breadth, shifting both Recall upward and Precision downward."
      }
    },
    {
      "number": 49,
      "topic": "Bibliographic Searching Strategies & Katz's Reference Question Types",
      "question": "A student already knows one useful book—*Introduction to Reference Work* by William A. Katz—looks up its OPAC record, clicks on its subject heading *Reference services (Libraries)*, and locates similar books by other authors. Which bibliographic search strategy is this?",
      "options": {
        "A": "General-to-specific approach",
        "B": "Specific-to-general approach",
        "C": "Directional guidance",
        "D": "Ready reference cross-checking"
      },
      "answer": "B",
      "explanation": "Starting from one known item (Katz's book) and tracing its OPAC subject headings to find broader/related books is the Specific-to-General approach.",
      "wrongExplanations": {
        "A": "The general-to-specific approach starts broadly in a thesaurus or subject heading list before narrowing down, rather than starting from a known book.",
        "C": "Directional guidance points patrons to physical locations or facilities rather than tracing subject headings from an OPAC record.",
        "D": "Ready reference cross-checking verifies quick facts across almanacs or directories rather than expanding from one monograph's OPAC record."
      }
    },
    {
      "number": 50,
      "topic": "Bibliographic Searching Strategies & Katz's Reference Question Types",
      "question": "Which modern search technique uses *\"Cited by\"* in Google Scholar, Scopus, or Web of Science to find **later** works that cite a known key article?",
      "options": {
        "A": "Backward citation chaining",
        "B": "Forward citation chaining",
        "C": "Alphabetical thesaurus browsing",
        "D": "Stop-word elimination"
      },
      "answer": "B",
      "explanation": "Forward citation chaining uses 'Cited by' links in Scopus, Web of Science, or Google Scholar to move forward in time to newer citing papers.",
      "wrongExplanations": {
        "A": "Backward citation chaining inspects a paper's reference list to find **older** sources it cited, moving backward in time.",
        "C": "Alphabetical thesaurus browsing navigates controlled vocabulary terms (BT/NT/RT) rather than tracking later citing articles.",
        "D": "Stop-word elimination removes common function words like *the* or *of* during concept breakdown rather than tracing citations."
      }
    },
    {
      "number": 51,
      "topic": "Bibliographic Searching Strategies & Katz's Reference Question Types",
      "question": "In the **general-to-specific approach**, what is a **syndetic structure**?",
      "options": {
        "A": "A broken hyperlink in a library discovery system",
        "B": "The network of relationships between terms in a thesaurus or subject heading list (BT, NT, RT, USE/UF) providing a logical map of a subject's concepts and vocabulary",
        "C": "A list of stop words excluded from Boolean queries",
        "D": "A floor plan showing library call number ranges"
      },
      "answer": "B",
      "explanation": "Network of relationships between terms in a thesaurus/subject heading list mapping concepts and vocabulary",
      "wrongExplanations": {
        "A": "A broken hyperlink is a web connectivity error, whereas a syndetic structure is the deliberate cross-reference map inside a thesaurus.",
        "C": "Stop-word lists contain functional words excluded from queries, not the hierarchical and associative term links of a vocabulary.",
        "D": "A floor plan shows physical shelf arrangements in a building rather than conceptual relationships among controlled terms."
      }
    },
    {
      "number": 52,
      "topic": "Bibliographic Searching Strategies & Katz's Reference Question Types",
      "question": "In a controlled vocabulary's syndetic structure, which relationship directs a searcher from a **non-preferred term** to the **authorised term** (for example, *Electronic books* → *E-books*)?",
      "options": {
        "A": "Broader Term (BT)",
        "B": "Narrower Term (NT)",
        "C": "Related Term (RT)",
        "D": "USE / Used For (UF)"
      },
      "answer": "D",
      "explanation": "USE / Used For (UF) is the syndetic cross-reference linking non-preferred synonyms to the authorized controlled vocabulary heading.",
      "wrongExplanations": {
        "A": "Broader Term (BT) links an authorised term up to a wider parent concept rather than redirecting from a non-preferred synonym.",
        "B": "Narrower Term (NT) links an authorised term down to a more specific subtopic rather than replacing a non-preferred term.",
        "C": "Related Term (RT) connects distinct authorised terms at the same hierarchical level rather than directing from unauthorised synonyms."
      }
    },
    {
      "number": 53,
      "topic": "Bibliographic Searching Strategies & Katz's Reference Question Types",
      "question": "Which controlled vocabulary is produced by the **U.S. National Library of Medicine** and uses both an alphabetical listing and a **tree (hierarchical) structure** to index **PubMed/MEDLINE**?",
      "options": {
        "A": "Sears List of Subject Headings (SLSH)",
        "B": "Medical Subject Headings (MeSH)",
        "C": "Library of Congress Subject Headings (LCSH)",
        "D": "Malaysian Citation Index (MyCite)"
      },
      "answer": "B",
      "explanation": "Medical Subject Headings (MeSH), maintained by the U.S. National Library of Medicine, uses both alphabetical lists and hierarchical tree structures to index PubMed/MEDLINE.",
      "wrongExplanations": {
        "A": "Sears List of Subject Headings (SLSH) is designed for small public and school libraries, not medical indexing in PubMed.",
        "C": "Library of Congress Subject Headings (LCSH) is a general-purpose library vocabulary rather than NLM's specialized biomedical tree system.",
        "D": "MyCite is Malaysia's national citation database rather than a U.S. National Library of Medicine controlled vocabulary."
      }
    },
    {
      "number": 54,
      "topic": "Bibliographic Searching Strategies & Katz's Reference Question Types",
      "question": "According to **William A. Katz**, which type of reference question concerns the library building or services rather than information content (e.g., *\"Where is the journal section?\"* or *\"How do I book a discussion room?\"*) and may occasionally hide a deeper information need?",
      "options": {
        "A": "Ready reference question",
        "B": "Directional question",
        "C": "Specific-search question",
        "D": "Research question"
      },
      "answer": "B",
      "explanation": "In William A. Katz's classification, Directional questions ask about building locations or procedures—though librarians must stay alert for hidden research needs behind them.",
      "wrongExplanations": {
        "A": "Ready reference questions seek quick factual answers from handbooks or directories rather than building locations or room-booking procedures.",
        "C": "Specific-search questions request a focused set of books or articles on an assignment topic rather than library facility directions.",
        "D": "Research questions require extensive, multi-source investigation rather than simple directional guidance about the library building."
      }
    },
    {
      "number": 55,
      "topic": "Bibliographic Searching Strategies & Katz's Reference Question Types",
      "question": "Which type of reference question in **Katz's classification** is the **most common** in academic libraries, asks for a manageable selection of books, articles, or reports on a focused topic for an assignment or presentation, and requires most of the six search steps?",
      "options": {
        "A": "Directional question",
        "B": "Ready reference question",
        "C": "Specific-search question (specific needs question)",
        "D": "General-to-specific thesaurus question"
      },
      "answer": "C",
      "explanation": "Specific-Search (specific needs) questions are the most frequent academic library inquiries, seeking a focused set of sources for an assignment using most of the 6 search steps.",
      "wrongExplanations": {
        "A": "Directional questions ask about building locations or policies and are answered immediately without needing the six-step search process.",
        "B": "Ready reference questions require a single quick fact from a factual tool rather than a curated selection of books and reports.",
        "D": "General-to-specific thesaurus searching is a bibliographic search approach, not one of Katz's four reference question types."
      }
    }
  ]
};
