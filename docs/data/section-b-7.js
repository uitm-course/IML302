// Chapter 7 Section B Structured Practice Data
window.IML302_SECTION_B = {
  "chapter": 7,
  "title": "Seven Layers of Reference and Social Media Analytics",
  "shortTitle": "Seven Layers of SMA",
  "clo": "CLO2 & CLO3",
  "stats": {
    "secBCount": 14,
    "secBMarks": 140
  },
  "sectionB": [
    {
      "number": 1,
      "title": "Overview of Social Media Analytics & Why the Seven Layers Matter",
      "marks": 10,
      "body": "(a) Define **social media analytics** and explain **THREE (3)** characteristics of social media data that differentiate it from traditional business analytics, stating why a structured framework is required. *(4 Marks)*  \n(b) Explain what it means for libraries to move beyond **\"vanity metrics\"** and describe the **FOUR (4)** overarching reasons why the Seven Layers matter in libraries (*Better reference services, Smarter collection decisions, Stronger outreach, More personalized user support*). *(6 Marks)*",
      "modelAnswer": "* **(a) Definition & Data Characteristics (4m):**\n  * **Definition (1m):** Social media analytics merges **art and science** to extract meaningful insights from vast, **semi-structured and unstructured** user-generated social media data.\n  * **Three Characteristics & Framework Need (3m — 0.75m each + 0.75m rationale):** (1) **High volume** of massive daily posts/interactions; (2) **Real-time nature** requiring continuous tracking; (3) **Diversity** of formats (text, links, networks, mobile, spatial, search). Because it differs sharply from traditional structured business analytics, specialized tools and a structured framework (Seven Layers) are required to break complexity into manageable components.\n* **(b) Moving Beyond Vanity Metrics & Why the 7 Layers Matter (6m):**\n  * **Vanity Metrics vs. Insights (2m):** Vanity metrics (raw follower counts, passive likes) do not show real user needs or service impact; Khan's framework transforms data into actionable institutional intelligence for adaptive, personalized, data-driven library support.\n  * **Four Pillars (4m — 1m each):**\n    1. **Better reference services:** Understand real user questions and respond more effectively.\n    2. **Smarter collection decisions:** Use evidence from trends, interests, and demand patterns.\n    3. **Stronger outreach:** Improve campaigns, partnerships, and community engagement.\n    4. **More personalized user support:** Tailor services to users' behaviors, needs, devices, and locations.",
      "rubric": [
        {
          "label": "(a) Definition & Data Characteristics (4m)",
          "marks": 4.0
        },
        {
          "label": "(b) Moving Beyond Vanity Metrics & Why the 7 Layers Matter (6m)",
          "marks": 6.0
        }
      ]
    },
    {
      "number": 2,
      "title": "The Seven Layers Framework & Holistic Integration",
      "marks": 10,
      "body": "(a) List and briefly describe all **SEVEN (7)** layers of Gohar F. Khan's (2015) Social Media Analytics framework. *(7 Marks)*  \n(b) Explain the statement that each layer can be analyzed *\"independently or in conjunction to paint a holistic picture,\"* illustrating your answer with a practical library scenario that combines at least **THREE (3)** layers. *(3 Marks)*",
      "modelAnswer": "* **(a) All Seven Layers (7m — 1m each for name + accurate brief description):**\n  1. **Text Analytics:** Extracting sentiment, topics, trends, and intent from unstructured user-generated text (posts, comments, reviews, tweets).\n  2. **Network Analytics:** Mapping social ties/connections (nodes and edges) to identify influencers, community clusters, and information flow.\n  3. **Actions Analytics:** Measuring explicit user actions (likes, shares, retweets, comments, mentions, tags, clicks) to gauge engagement, popularity, and campaign success.\n  4. **Hyperlink Analytics:** Examining embedded URLs (in-links, out-links, co-links) to trace web traffic sources, pathways, visibility, and partnerships.\n  5. **Mobile Analytics:** Analyzing user interactions, demographics, feature usage, and retention across mobile websites and mobile apps.\n  6. **Location Analytics:** Analyzing geospatial data (postal address, lat/long, GPS, IP) to map audience distribution and tailor location-based outreach.\n  7. **Search Engine Analytics:** Analyzing SEO factors (SERP ranking, organic traffic) and search trends/queries to improve discoverability and align services with demand.\n* **(b) Holistic Integration Scenario (3m):**\n  * **Explanation (1m):** Each layer captures one dimension independently, but combining layers reveals cause-and-effect across user behavior.\n  * **Combined Library Scenario (2m):** E.g., launching a new data science workshop—**Search Engine Analytics** spots rising keyword demand for *\"data science\"*; **Actions Analytics** compares shares/clicks between video vs. poster promos; **Network Analytics** identifies student club influencers to amplify the campaign; **Text Analytics** checks post-event comments for feedback sentiment.",
      "rubric": [
        {
          "label": "(a) All Seven Layers (7m — 1m each for name + accurate brief description)",
          "marks": 7.0
        },
        {
          "label": "(b) Holistic Integration Scenario (3m)",
          "marks": 3.0
        }
      ]
    },
    {
      "number": 3,
      "title": "Layer 1 — Text Analytics: Text Types, Core Techniques & NLP",
      "marks": 10,
      "body": "(a) Distinguish between **Dynamic Text** and **Static Text** in social media, providing **ONE (1)** library-related example for each. *(3 Marks)*  \n(b) Explain the **THREE (3)** core concepts/techniques of Text Analytics (**Sentiment Analysis**, **Trend Mining**, and **Intent Mining**), giving **ONE (1)** concrete library reference example for each. *(4.5 Marks)*  \n(c) Briefly explain the role of **Natural Language Processing (NLP)** preprocessing steps and **topic modeling** in Text Analytics. *(2.5 Marks)*",
      "modelAnswer": "* **(a) Dynamic Text vs. Static Text (3m):**\n  * **Dynamic Text (1.5m):** Real-time, short, fluid, continuously/frequently updated content (tweets, comments, captions, reviews); e.g., a student's tweet: *\"This library event is amazing!\"*\n  * **Static Text (1.5m):** More structured/stable, longer-form content remaining unchanged after posting (blog articles, lengthy forum discussions); e.g., a library blog post explaining research skills.\n* **(b) Three Core Techniques with Library Examples (4.5m — 1.5m each):**\n  1. **Sentiment Analysis:** Identifies emotional polarity (Positive, Negative, Neutral). *Library example:* Classifying comments on the library app (*\"very helpful and easy to use\"* = Positive) vs. complaints about slow Wi-Fi or overdue fines (= Negative) to monitor satisfaction.\n  2. **Trend Mining:** Captures recurring themes and emerging topics over time. *Library example:* Noticing repeated mentions of *\"AI assignment\"*, *\"data science resources\"*, or *\"machine learning\"* to prioritize acquiring resources and subject guides.\n  3. **Intent Mining:** Determines what the user is trying to do or intends to act on. *Library example:* Mining queries like *\"Do you have e-books on research methods?\"* to recognize active resource-seeking intent and adjust promotion or reference support.\n* **(c) NLP Preprocessing & Topic Modeling (2.5m):**\n  * **NLP Preprocessing (1.5m):** Tokenization (splitting text into words/tokens), stemming and lemmatization (reducing words to root/base forms), and stop-word removal (filtering common words like *the*, *is*) clean raw text for analysis.\n  * **Topic Modeling (1m):** Algorithms like **LDA (Latent Dirichlet Allocation)** and word clouds (e.g., via Voyant Tools) uncover prominent recurring themes across large text corpora such as virtual reference transcripts.",
      "rubric": [
        {
          "label": "(a) Dynamic Text vs. Static Text (3m)",
          "marks": 3.0
        },
        {
          "label": "(b) Three Core Techniques with Library Examples (4.5m — 1.5m each)",
          "marks": 4.5
        },
        {
          "label": "(c) NLP Preprocessing & Topic Modeling (2.5m)",
          "marks": 2.5
        }
      ]
    },
    {
      "number": 4,
      "title": "Layer 1 — Text Analytics: Workflow, Illustrative Library Scenarios & Tools",
      "marks": 10,
      "body": "(a) Outline the **FIVE (5)** steps of the Text Analytics process (*Collect Text Data → Clean & Organize Text → Analyze Patterns → Generate Insights → Take Action*). *(2.5 Marks)*  \n(b) Analyze the following **THREE (3)** patron social media posts from the Chapter 7 Infographics by stating the relevant analytical technique, interpretation, and recommended library action for each:\n* (i) *\"The library Wi-Fi is so slow today.\"* *(1.5 Marks)*\n* (ii) *\"Anyone knows good references for machine learning?\"* *(1.5 Marks)*\n* (iii) *\"Can I access JSTOR from home?\"* *(1.5 Marks)*  \n(c) Describe **THREE (3)** Text Analytics tools (**Semantria**, **Lexalytics**, **Voyant Tools**) and list the **THREE (3)** key metrics monitored in this layer. *(3 Marks)*",
      "modelAnswer": "* **(a) Five-Step Text Analytics Process (2.5m — 0.5m each):**\n  1. **Collect Text Data:** Gather tweets, posts, comments, reviews.\n  2. **Clean & Organize Text:** Remove noise, duplicates, and irrelevant words.\n  3. **Analyze Patterns:** Run sentiment, topic/trend, and intent analysis.\n  4. **Generate Insights:** Determine what users feel and need.\n  5. **Take Action:** Improve library services, collections, FAQs, and communication.\n* **(b) Three Illustrative Library Comments (4.5m — 1.5m each: 0.5m technique, 0.5m interpretation, 0.5m action):**\n  * **(i) *\"The library Wi-Fi is so slow today.\"*:** Technique = **Sentiment Analysis**; Interpretation = **Negative sentiment** signaling a potential service/infrastructure issue; Action = Alert IT/facilities and communicate updates promptly to patrons.\n  * **(ii) *\"Anyone knows good references for machine learning?\"*:** Technique = **Trend Mining**; Interpretation = Recurring **topic trend** and likely **information need**; Action = Create/promote a machine learning subject guide, acquire relevant e-books/journals, or run a workshop.\n  * **(iii) *\"Can I access JSTOR from home?\"*:** Technique = **Intent Mining**; Interpretation = **Intent to seek help/remote resource access**; Action = Update FAQs/response scripts, create clear off-campus EZproxy/authentication tutorials, and reply with direct login steps.\n* **(c) Tools & Key Metrics (3m):**\n  * **Tools (2.25m — 0.75m each):** **Semantria** (conducts text analysis inside Excel with accessible visualizations); **Lexalytics** (performs large-scale sentiment and intent analysis on social media data); **Voyant Tools** (open-source text mining/word cloud & corpus exploration).\n  * **Three Key Metrics (0.75m — 0.25m each):** Sentiment score, top keywords, recurring themes.",
      "rubric": [
        {
          "label": "(a) Five-Step Text Analytics Process (2.5m — 0.5m each)",
          "marks": 2.5
        },
        {
          "label": "(b) Three Illustrative Library Comments (4.5m — 1.5m each: 0.5m technique, 0.5m interpretation, 0.5m action)",
          "marks": 4.5
        },
        {
          "label": "(c) Tools & Key Metrics (3m)",
          "marks": 3.0
        }
      ]
    },
    {
      "number": 5,
      "title": "Layer 2 — Network Analytics: Graph Concepts, Centrality & Network Types",
      "marks": 10,
      "body": "(a) Define **Nodes** and **Links/Edges**, and contrast **Directed** versus **Undirected** relationships with one social media platform example each. *(3 Marks)*  \n(b) Define and contrast the **THREE (3)** centrality metrics (**Degree Centrality**, **Betweenness Centrality**, and **Closeness Centrality**), explaining why each matters to a library's social network. *(4 Marks)*  \n(c) Describe **THREE (3)** out of the **FOUR (4)** Social Media Network Types (*Friendship Networks, Follow-Following Networks, Fan Networks, Professional Networks*) with platform examples. *(3 Marks)*",
      "modelAnswer": "* **(a) Nodes, Links & Directed vs. Undirected (3m):**\n  * **Nodes & Links (1m):** **Nodes (Vertices)** are entities (patrons, librarians, organizations, clubs); **Links (Edges/Ties)** are connections or interactions between them (friendships, follows, mentions, retweets).\n  * **Directed vs. Undirected (2m):** **Directed** relationships are one-way without mandatory reciprocation (e.g., following an account on Twitter) [1m]; **Undirected** relationships are mutual/two-way (e.g., Facebook friendships) [1m].\n* **(b) Three Centrality Metrics (4m):**\n  * **Degree Centrality (1.33m):** Counts direct connections a node has (popularity); identifies well-connected library followers who can widely expose announcements.\n  * **Betweenness Centrality (1.33m):** Measures how often a node lies on the shortest path between other nodes (bridge/broker role controlling information flow); identifies student leaders or faculty liaisons connecting separate campus groups (e.g., postgrads and undergrads).\n  * **Closeness Centrality (1.34m):** Measures how close a node is to all other nodes in the network (speed of information diffusion); identifies users who can spread urgent library notices rapidly across the entire network.\n* **(c) Three Social Media Network Types (3m — any 3 × 1m each):**\n  1. **Friendship Networks:** Mutual connections between users (e.g., **Facebook**).\n  2. **Follow-Following Networks:** One-way updates where users follow others without requiring reciprocation (e.g., **Twitter**).\n  3. **Fan Networks:** Users subscribe to content creators (e.g., **YouTube**).\n  4. **Professional Networks:** Connections formed around professional/career ties (e.g., **LinkedIn**).",
      "rubric": [
        {
          "label": "(a) Nodes, Links & Directed vs. Undirected (3m)",
          "marks": 3.0
        },
        {
          "label": "(b) Three Centrality Metrics (4m)",
          "marks": 4.0
        },
        {
          "label": "(c) Three Social Media Network Types (3m — any 3 × 1m each)",
          "marks": 3.0
        }
      ]
    },
    {
      "number": 6,
      "title": "Layer 2 — Network Analytics: Library Applications & Tools",
      "marks": 10,
      "body": "(a) Explain **THREE (3)** applications of Network Analytics in library reference services (*Identifying Influential Patrons, Mapping Collaborative Networks, Enhancing Information Flow*), incorporating the library webinar outreach example. *(4.5 Marks)*  \n(b) Describe any **FIVE (5)** Network Analytics tools covered in Chapter 7 (**NodeXL**, **UCINET/NetDraw**, **Pajek**, **NetMiner**, **Flocker**, **Reach**, **Mentionmapp**, **Gephi**) and state the **THREE (3)** key metrics of Network Analytics. *(5.5 Marks)*",
      "modelAnswer": "* **(a) Three Library Applications (4.5m — 1.5m each):**\n  1. **Identifying Influential Patrons:** Detecting users with large followings or high interaction rates (student leaders, lecturers, reading clubs) to serve as library ambassadors—e.g., partnering with active Twitter/LinkedIn influencers to amplify upcoming online webinars and educational events.\n  2. **Mapping Collaborative Networks:** Mapping ties with universities, schools, researchers, faculty pages, and community partners to strengthen resource sharing, literacy campaigns, and joint research support events.\n  3. **Enhancing Information Flow:** Tracking how quickly and widely announcements (e.g., a new service) spread and spotting bridge accounts connecting the library to diverse groups (undergraduates, postgraduates, local communities).\n* **(b) Five Tools & Three Key Metrics (5.5m):**\n  * **Any Five Tools (4.75m — 0.95m each):**\n    * **NodeXL:** Free Microsoft Excel add-in for SNA & visualization across Facebook (co-likes/co-comments), Twitter (followers/tweets), and YouTube.\n    * **UCINET:** Windows SNA software paired with **NetDraw** for visualization (limited-period free version).\n    * **Pajek:** Free non-commercial Windows software built for analyzing/visualizing large networks with thousands of nodes and edges.\n    * **NetMiner:** Trial-available software for large-scale SNA exploration and visualization.\n    * **Flocker:** Real-time Twitter tool analyzing retweet and mention networks.\n    * **Reach:** Online platform mapping Twitter hashtag networks and influential accounts in conversations.\n    * **Mentionmapp:** Visualizes Twitter mention networks showing user connections via mentions.\n    * **Gephi:** Open-source network visualization/graph exploration tool (Study Notes).\n  * **Three Key Metrics (0.75m — 0.25m each):** Degree centrality, betweenness, community clusters *(also accept density/closeness centrality)*.",
      "rubric": [
        {
          "label": "(a) Three Library Applications (4.5m — 1.5m each)",
          "marks": 4.5
        },
        {
          "label": "(b) Five Tools & Three Key Metrics (5.5m)",
          "marks": 5.5
        }
      ]
    },
    {
      "number": 7,
      "title": "Layer 3 — Actions Analytics: Key Actions, Engagement Formula & Insights",
      "marks": 10,
      "body": "(a) Describe **FIVE (5)** key social media actions (**Likes & Dislikes, Shares & Retweets, Mentions & Tagging, Comments, Clicks**) and explain what each indicates in a library setting. *(5 Marks)*  \n(b) State the **Engagement Rate** formula and calculate the Engagement Rate for a library promotional post that receives **120 likes, 45 shares, and 35 comments** out of **4,000 impressions**. *(2 Marks)*  \n(c) Explain the **FOUR (4)** key dimensions that Actions Analytics reveals (*Engagement, Popularity, Influence, Interest & Intent*). *(3 Marks)*",
      "modelAnswer": "* **(a) Five Key Social Media Actions (5m — 1m each):**\n  1. **Likes & Dislikes (and Reactions):** Basic indicators of user preference, sentiment, and acceptance/rejection (e.g., liking a new book post).\n  2. **Shares & Retweets (Reposts):** Show virality and how content diffuses/amplifies across networks (e.g., retweeting a library research tip).\n  3. **Mentions & Tagging:** Reveal interpersonal connections and outreach (e.g., `@library` or tagging a friend), helping identify influencers.\n  4. **Comments (and Replies):** Richer engagement where users express detailed opinions, feedback, or questions (e.g., asking about database access).\n  5. **Clicks (Click-throughs):** Measure interest in embedded links/campaigns even when users do not leave visible likes (e.g., clicking an online event registration link).\n* **(b) Engagement Rate Formula & Calculation (2m):**\n  * **Formula (1m):** $\\text{Engagement Rate} = \\frac{\\text{Interactions (Likes + Shares + Comments)}}{\\text{Impressions / Followers}} \\times 100\\%$\n  * **Calculation (1m):** $\\frac{120 + 45 + 35}{4,000} \\times 100\\% = \\frac{200}{4,000} \\times 100\\% = \\mathbf{5.0\\%}$\n* **(c) Four Insights Revealed (3m — 0.75m each):**\n  1. **Engagement:** How actively users respond to library content.\n  2. **Popularity:** Which posts, events, or topics attract the greatest attention.\n  3. **Influence:** Who spreads information and amplifies reach across networks.\n  4. **Interest & Intent:** What users want to explore or learn more about (helping predict future behavior).",
      "rubric": [
        {
          "label": "(a) Five Key Social Media Actions (5m — 1m each)",
          "marks": 5.0
        },
        {
          "label": "(b) Engagement Rate Formula & Calculation (2m)",
          "marks": 2.0
        },
        {
          "label": "(c) Four Insights Revealed (3m — 0.75m each)",
          "marks": 3.0
        }
      ]
    },
    {
      "number": 8,
      "title": "Layer 3 — Actions Analytics: Workflow, Library Scenarios & Tools",
      "marks": 10,
      "body": "(a) Outline the **FIVE (5)** steps of the Actions Analytics process and explain **THREE (3)** applications of Actions Analytics in libraries (tracking engagement, understanding patron/format preferences, measuring campaign success). *(5 Marks)*  \n(b) Interpret the following **TWO (2)** library scenarios from the Actions Analytics Infographic and recommend the librarian's next action:\n* (i) One student repeatedly shares the library's webinar post and tags friends. *(1.25 Marks)*\n* (ii) A post promoting a new digital archive receives many link clicks but very few likes. *(1.25 Marks)*  \n(c) Describe the **THREE (3)** Actions Analytics tools (**Hootsuite**, **Facebook Insights**, **TweetReach**) and state the **THREE (3)** key metrics. *(2.5 Marks)*",
      "modelAnswer": "* **(a) 5-Step Process & Three Library Applications (5m):**\n  * **5-Step Process (2m — 0.4m each):** (1) Collect action data (likes, shares, comments, mentions, clicks); (2) Organize by type; (3) Analyze patterns (compare top-performing posts); (4) Generate insights (what users value & who influences); (5) Take action (refine services & communication).\n  * **Three Library Applications (3m — 1m each):**\n    1. *Tracking User Engagement with Library Resources:* Comparing engagement on e-books, workshops, storytelling, or database training posts to guide curation.\n    2. *Understanding Patron Preferences & Formats:* Comparing digital vs. physical book posts, and comparing short videos, infographics, carousel posts, and event posters to refine content strategy.\n    3. *Analyzing Campaign Success:* Measuring registration link clicks, likes, shares, and comments on virtual reading events or new digital archive launches.\n* **(b) Two Library Scenario Interpretations (2.5m):**\n  * **(i) Student repeatedly shares webinar post & tags friends (1.25m):** Indicates the student acts as an **influencer/amplifier**; the library can collaborate with this student to co-promote future events and expand outreach.\n  * **(ii) Digital archive post gets many link clicks but few likes (1.25m):** Indicates strong **active user interest** in the archive even without visible social reactions; clicks still matter, so the library should keep promoting the archive and track referral conversions.\n* **(c) Tools & Key Metrics (2.5m):**\n  * **Tools (1.75m):** **Hootsuite** (manages multiple social profiles and tracks cross-platform interactions) [0.6m]; **Facebook Insights** (detailed Facebook page analytics on likes, shares, comments, reach) [0.6m]; **TweetReach** (tracks tweet reach and impressions for Twitter campaigns) [0.55m].\n  * **Key Metrics (0.75m — 0.25m each):** Engagement rate, click-throughs, shares.",
      "rubric": [
        {
          "label": "(a) 5-Step Process & Three Library Applications (5m)",
          "marks": 5.0
        },
        {
          "label": "(b) Two Library Scenario Interpretations (2.5m)",
          "marks": 2.5
        },
        {
          "label": "(c) Tools & Key Metrics (2.5m)",
          "marks": 2.5
        }
      ]
    },
    {
      "number": 9,
      "title": "Layer 4/5 — Hyperlink Analytics: Link Types, Applications & Tools",
      "marks": 10,
      "body": "(a) Define and distinguish among **In-Links**, **Out-Links**, and **Co-Links**, giving **ONE (1)** library example for each. *(4.5 Marks)*  \n(b) Explain **THREE (3)** applications of Hyperlink Analytics in library reference services (*Tracking External Citations, Analyzing User Pathways [including broken bio linktrees], Building Collaborative Networks, Enhancing Search Engine Visibility*), referencing the public library campaign and local news site example. *(3 Marks)*  \n(c) Describe the **THREE (3)** Hyperlink Analytics tools (**VOSON**, **Webometric Analyst**, **Open Site Explorer**) and state the **THREE (3)** key metrics. *(2.5 Marks)*",
      "modelAnswer": "* **(a) Three Types of Hyperlinks (4.5m — 1.5m each: 1m definition + 0.5m library example):**\n  1. **In-Links (Inbound Links / Backlinks):** Hyperlinks from external websites directing traffic *toward* a target website, boosting visibility and SEO ranking. *Example:* A university/education blog linking to the library's digital archive.\n  2. **Out-Links (Outbound Links):** Hyperlinks originating *from* a website or social post that send users to external sites, showing partnerships/resources. *Example:* A library webpage linking to JSTOR, Scopus, or partner institutions.\n  3. **Co-Links:** Occur when *two different websites both receive hyperlinks from the same third-party source*, indicating thematic similarity or collaborative relevance. *Example:* A news article linking to both a public library and an academic journal/research center.\n* **(b) Three Library Applications & News Site Example (3m):**\n  * **Any Three Applications (2.25m — 0.75m each):**\n    1. *Tracking External Citations:* Monitoring how often catalogs, digital archives, or reading lists are cited/linked by blogs, academic sites, or news portals.\n    2. *Analyzing User Pathways:* Identifying which social posts send traffic to the catalog, LibGuides, or repositories—and diagnosing **broken redirect links in social media bio linktrees** blocking database proxy portals.\n    3. *Building Collaborative Networks:* Using out-links/co-links to find partner organizations users visit.\n    4. *Enhancing Search Engine Visibility (SEO):* Using high-quality in-links to boost search rankings.\n  * **Local News Site Example (0.75m):** When a prominent local news site repeatedly links to a public library's new digital collection campaign and drives traffic, the library can initiate formal collaboration with that news site.\n* **(c) Tools & Key Metrics (2.5m):**\n  * **Tools (1.75m):** **VOSON** (constructs and visualizes hyperlink networks) [0.6m]; **Webometric Analyst** (web impact analysis of in-links and out-links) [0.6m]; **Open Site Explorer** (researches/compares backlinks and competitive link activity) [0.55m].\n  * **Key Metrics (0.75m — 0.25m each):** In-links, out-links, referral traffic.",
      "rubric": [
        {
          "label": "(a) Three Types of Hyperlinks (4.5m — 1.5m each: 1m definition + 0.5m library example)",
          "marks": 4.5
        },
        {
          "label": "(b) Three Library Applications & News Site Example (3m)",
          "marks": 3.0
        },
        {
          "label": "(c) Tools & Key Metrics (2.5m)",
          "marks": 2.5
        }
      ]
    },
    {
      "number": 10,
      "title": "Layer 5/4 — Mobile Analytics: Areas, Key Aspects, Applications & Tools",
      "marks": 10,
      "body": "(a) Contrast **Mobile Web Analytics** and **Mobile Apps Analytics** with one library example each. *(2.5 Marks)*  \n(b) Explain the **FOUR (4)** Key Aspects of Mobile Analytics (*User Behavior Tracking, User Demographics, Engagement & Retention [including DAU/MAU], and In-App Purchases & Revenue adapted to library service usage*). *(4 Marks)*  \n(c) Explain how a library should respond to **TWO (2)** mobile analytics findings—(i) high journal search time alongside low book-hold usage, and (ii) smartphone dominance over tablets plus repeated remote database access queries—and briefly describe **THREE (3)** Mobile Analytics tools (**Google Mobile Analytics**, **Mixpanel**, **Countly**). *(3.5 Marks)*",
      "modelAnswer": "* **(a) Mobile Web vs. Mobile Apps Analytics (2.5m):**\n  * **Mobile Web Analytics (1.25m):** Tracks behavior on mobile-optimized websites (device type, screen resolution, mobile OS, pages visited, navigation); e.g., a student using a phone browser to search the library catalog.\n  * **Mobile Apps Analytics (1.25m):** Analyzes interactions inside native mobile apps (sessions, features used, demographics, retention, in-app actions); e.g., a student opening the library mobile app to place a book hold, renew loans, or book a study room.\n* **(b) Four Key Aspects of Mobile Analytics (4m — 1m each):**\n  1. **User Behavior Tracking:** Monitoring clicks, taps, swipes, time spent on specific screens, and navigation paths.\n  2. **User Demographics:** Analyzing age, location, device type (smartphone vs. tablet), and user group patterns to tailor app design.\n  3. **Engagement & Retention:** Measuring usage frequency, session duration, repeat visits, retention rates, and **DAU/MAU (Daily/Monthly Active Users)**.\n  4. **In-App Purchases & Revenue:** Tracking paid transactions/revenue drivers in commercial apps; in non-profit libraries, adapted to **service usage and feature value**.\n* **(c) Library Scenarios & Tools (3.5m):**\n  * **Scenario Responses (1.5m — 0.75m each):**\n    * *(i) High journal search vs. low book holds:* Prioritize enhancing journal search/access features and simplify or promote lesser-known features like book holds.\n    * *(ii) Smartphone dominance + repeated remote DB queries:* Optimize responsive UI primarily for smartphone screens (rather than tablets) and publish a clearer mobile FAQ/guide for remote database login (and monitor WhatsApp reference latency).\n  * **Three Tools (2m — ~0.67m each):** **Google Mobile Analytics** (app usage, demographics, engagement); **Mixpanel** (user interactions, engagement, retention, conversion rates); **Countly** (real-time mobile behavior and engagement platform). *(Key metrics: session duration, feature usage, retention.)*",
      "rubric": [
        {
          "label": "(a) Mobile Web vs. Mobile Apps Analytics (2.5m)",
          "marks": 2.5
        },
        {
          "label": "(b) Four Key Aspects of Mobile Analytics (4m — 1m each)",
          "marks": 4.0
        },
        {
          "label": "(c) Library Scenarios & Tools (3.5m)",
          "marks": 3.5
        }
      ]
    },
    {
      "number": 11,
      "title": "Layer 6 — Location Analytics: Data Sources, Categories, Applications & Tools",
      "marks": 10,
      "body": "(a) Describe the **FOUR (4)** sources of location data (**Postal Address, Latitude & Longitude, GPS-Based, IP-Based**) with examples and notes on precision. *(4 Marks)*  \n(b) Contrast **Business Data-Driven Location Analytics** and **Social Media Data-Driven Location Analytics**. *(2 Marks)*  \n(c) Explain **THREE (3)** library applications of Location Analytics (referencing the underserved-neighborhood branch/mobile library decision and evening city-centre remote logins) and describe **THREE (3)** Location Analytics tools (**Tweepsmap**, **Google Fusion Tables**, **Esri**). *(4 Marks)*",
      "modelAnswer": "* **(a) Four Sources of Location Data (4m — 1m each):**\n  1. **Postal Address:** City names, locality, and postal/ZIP codes (e.g., `560001`); coarse administrative level.\n  2. **Latitude & Longitude:** Exact geographic coordinates on Earth's surface (e.g., `12.9716° N, 77.5946° E`), typically gathered via GPS; high precision.\n  3. **GPS-Based:** Global Positioning System data providing precise real-time tracking from mobile devices (e.g., live phone location for mapping/navigation).\n  4. **IP-Based:** Public IP addresses revealing a general internet connection location, usually down to city or region level (e.g., Bengaluru, Karnataka); moderate/coarse precision.\n* **(b) Business Data-Driven vs. Social Media Data-Driven Location Analytics (2m):**\n  * **Business Data-Driven (1m):** Analyzes customer location records stored in internal business databases to map/mine regional trends and support decisions like opening new branches.\n  * **Social Media Data-Driven (1m):** Uses GPS or IP-based data extracted from social media posts and interactions to map where audiences are active across regions.\n* **(c) Three Library Applications & Three Tools (4m):**\n  * **Three Applications (2m — ~0.67m each):**\n    1. *Geospatial Mapping of Library Users:* Mapping active followers, app users, and off-campus/commuter users by neighborhood/campus/district.\n    2. *Targeted Promotions:* Running location-specific campaigns in areas with high online engagement but low physical visits, or localizing messaging where engagement lags; recognizing that evening city-centre app logins show urban reliance on remote after-hours access.\n    3. *Service Improvement & Access Planning:* Using high digital demand in a neighborhood lacking a physical branch to justify a **new branch, mobile library stops, or pop-up events**.\n  * **Three Tools (2m — ~0.67m each):** **Tweepsmap** (analyzes geographic distribution of Twitter/X followers by country/state/city); **Google Fusion Tables** (geo-tags and visualizes tabular data overlaid on Google Maps); **Esri** (GIS software for advanced spatial mapping and analysis). *(Key metrics: heat maps, geo-distribution, high-demand areas.)*",
      "rubric": [
        {
          "label": "(a) Four Sources of Location Data (4m — 1m each)",
          "marks": 4.0
        },
        {
          "label": "(b) Business Data-Driven vs. Social Media Data-Driven Location Analytics (2m)",
          "marks": 2.0
        },
        {
          "label": "(c) Three Library Applications & Three Tools (4m)",
          "marks": 4.0
        }
      ]
    },
    {
      "number": 12,
      "title": "Layer 7 — Search Engine Analytics: Engine Types, SEO & Search Trends",
      "marks": 10,
      "body": "(a) Differentiate among the **THREE (3)** types of search engines (**Crawler-Based Search Engines**, **Directories**, **Metasearch Engines**) with one example each. *(3 Marks)*  \n(b) Explain the **THREE (3)** key SEO ranking factors (**Keyword Usage, Inbound Links, Page Structure**) and why higher SERP rankings matter for **organic traffic**. *(3 Marks)*  \n(c) Explain **FOUR (4)** insights revealed by **Search Trend Analytics** (*Keyword Popularity, Regional Interests, Emerging Trends, Seasonal Patterns*) using concrete examples from Chapter 7. *(4 Marks)*",
      "modelAnswer": "* **(a) Three Types of Search Engines (3m — 1m each):**\n  1. **Crawler-Based Search Engines:** Use automated bots/crawlers to scan, index, and update website databases (e.g., **Google, Bing**).\n  2. **Directories:** Manually compiled lists of websites submitted and reviewed/categorized by **human editors** (e.g., **Yahoo Directory**).\n  3. **Metasearch Engines:** Aggregate results from multiple search engines and display a combined result set (e.g., **Dogpile**).\n* **(b) Three Key SEO Factors & Organic Traffic (3m):**\n  * **Keyword Usage (0.75m):** Frequency and placement of relevant keywords in webpage content, headings, and metadata.\n  * **Inbound Links / In-Links (0.75m):** Number and quality of external sites linking to the page, signaling authority and relevance.\n  * **Page Structure (0.75m):** Technical quality including clean HTML, mobile optimization, and fast page loading speed.\n  * **Organic Traffic Rationale (0.75m):** Higher rankings in SERPs increase visibility and attract unpaid organic visitors to library resources.\n* **(c) Four Search Trend Analytics Insights (4m — 1m each):**\n  1. **Keyword Popularity:** Tracks which search terms are gaining or losing interest (e.g., rising searches for *\"data science\"* or *\"APA 7 citation\"*).\n  2. **Regional Interests:** Identifies where search queries originate geographically.\n  3. **Emerging Trends:** Predicts rising topics before they become mainstream (e.g., increasing searches for flu symptoms during flu season alerting health agencies).\n  4. **Seasonal Patterns:** Captures predictable annual peaks (e.g., *\"resume building\"* peaking in **January and early summer**, or exam past-papers peaking before mid-term/final exams).",
      "rubric": [
        {
          "label": "(a) Three Types of Search Engines (3m — 1m each)",
          "marks": 3.0
        },
        {
          "label": "(b) Three Key SEO Factors & Organic Traffic (3m)",
          "marks": 3.0
        },
        {
          "label": "(c) Four Search Trend Analytics Insights (4m — 1m each)",
          "marks": 4.0
        }
      ]
    },
    {
      "number": 13,
      "title": "Layer 7 — Search Engine Analytics: Library Applications, Internal Search & Tools",
      "marks": 10,
      "body": "(a) Explain **FOUR (4)** practical applications of Search Engine Analytics in library reference services (*Optimizing Library Websites for SEO, Monitoring Search Trends for User Queries, Tracking Internal User Search Patterns [e.g., \"how to access JSTOR\", \"cara buat citation\", zero-result searches, CTR], and Planning Timely Programs [seasonal resume-building workshops]*). *(6 Marks)*  \n(b) Describe the **FOUR (4)** Search Engine Analytics tools (**Google Trends**, **Google Search Console**, **SEMrush**, **Moz**) and list the **THREE (3)** key metrics of Search Engine Analytics. *(4 Marks)*",
      "modelAnswer": "* **(a) Four Library Applications of Search Engine Analytics (6m — 1.5m each):**\n  1. **Optimizing Library Websites for SEO:** Applying SEO best practices with user-centered keywords like *\"free research databases\"* or *\"digital book collection\"* so catalogs, e-book pages, research guides, and opening hours rank visibly on Google.\n  2. **Monitoring Search Trends for User Queries:** Using Google Trends to track spikes in topics like *\"data science\"*, *\"systematic review\"*, or *\"data science journals\"* and proactively promoting relevant books, journals, and subject guides.\n  3. **Tracking Internal User Search Patterns:** Inspecting internal site/OPAC search logs—including query volume, **click-through rate (CTR)**, and **zero-result searches**—to spot frequent unmet needs like *\"how to access JSTOR\"*, plagiarism tools, or colloquial queries like *\"cara buat citation\"*, prompting visible tutorials and **natural-language OPAC metadata**.\n  4. **Planning Timely Programs:** Using seasonal peaks (e.g., *\"resume building\"* in January/early summer) to schedule and promote career or academic workshops at peak demand times.\n* **(b) Four Tools & Three Key Metrics (4m):**\n  * **Four Tools (3.25m — ~0.81m each):**\n    1. **Google Trends:** Tracks search term popularity, seasonal peaks, and regional trends over time.\n    2. **Google Search Console:** Shows website performance in Google searches, including actual queries bringing users to the site.\n    3. **SEMrush:** Tracks keyword rankings, backlinks, and website traffic.\n    4. **Moz:** Comprehensive SEO tool supporting ranking improvement and keyword tracking.\n  * **Three Key Metrics (0.75m — 0.25m each):** Keyword trends, ranking, search queries.",
      "rubric": [
        {
          "label": "(a) Four Library Applications of Search Engine Analytics (6m — 1.5m each)",
          "marks": 6.0
        },
        {
          "label": "(b) Four Tools & Three Key Metrics (4m)",
          "marks": 4.0
        }
      ]
    },
    {
      "number": 14,
      "title": "Cross-Layer Case Study — Integrated Digital Reference Analytics Plan",
      "marks": 10,
      "body": "An academic library (such as Perpustakaan Tun Abdul Razak [PTAR] UiTM) faces three simultaneous challenges: low attendance at research workshops, frequent patron confusion over off-campus database login, and low adoption of its mobile library app.  \nDesign an integrated **FIVE-LAYER** analytics action plan by selecting any **FIVE (5)** of Gohar F. Khan's seven layers. For **each** selected layer, clearly state:\n1. What specific data or user behavior will be collected *(0.5 Mark per layer)*  \n2. One named software tool from Chapter 7 used to analyze it *(0.5 Mark per layer)*  \n3. The concrete, evidence-based reference service action the library will take *(1 Mark per layer)*  \n*(2 Marks × 5 Layers = 10 Marks)*",
      "modelAnswer": "*(Award **2 Marks per valid layer** up to 5 layers = 10 Marks: 0.5m specific data/behavior + 0.5m accurate Chapter 7 tool + 1m concrete library action addressing workshops, off-campus login confusion, or mobile app adoption. Accept any 5 of the 7 layers below.)*\n\n* **1. Text Analytics (2m):**\n  * *Data (0.5m):* Mine virtual reference chats, Facebook/Instagram comments, and complaints about off-campus EZproxy login and workshop topics.\n  * *Tool (0.5m):* **Semantria**, **Lexalytics**, or **Voyant Tools**.\n  * *Action (1m):* Use sentiment and intent mining to pinpoint exact off-campus login pain points, rewrite step-by-step FAQs, and design workshop topics matching trending student requests.\n* **2. Network Analytics (2m):**\n  * *Data (0.5m):* Map follower, mention, and retweet networks among faculty pages, student clubs, and active patrons.\n  * *Tool (0.5m):* **NodeXL**, **UCINET/NetDraw**, **Pajek**, **Flocker**, **Reach**, **Mentionmapp**, or **Gephi**.\n  * *Action (1m):* Recruit high-betweenness student club leaders and high-degree faculty accounts as library ambassadors to co-promote workshops and app downloads across isolated student clusters.\n* **3. Actions Analytics (2m):**\n  * *Data (0.5m):* Track likes, shares, comments, and registration link clicks across different workshop promo formats (short video vs. poster vs. carousel).\n  * *Tool (0.5m):* **Hootsuite**, **Facebook Insights**, or **TweetReach**.\n  * *Action (1m):* Drop low-performing poster formats, double down on high-click/high-share short video reels, and collaborate with repeat-sharing amplifiers.\n* **4. Hyperlink Analytics (2m):**\n  * *Data (0.5m):* Audit referral pathways, in-links, and social media bio linktree URLs pointing to the database login portal and app download page.\n  * *Tool (0.5m):* **VOSON**, **Webometric Analyst**, or **Open Site Explorer**.\n  * *Action (1m):* Fix broken redirect links causing off-campus login failures and partner with high-referring faculty/campus blogs to embed direct links to workshops and app stores.\n* **5. Mobile Analytics (2m):**\n  * *Data (0.5m):* Track mobile app DAU/MAU, session duration, screen drop-off points, device OS (Android/iOS), and feature usage.\n  * *Tool (0.5m):* **Google Mobile Analytics**, **Mixpanel**, or **Countly**.\n  * *Action (1m):* Redesign confusing mobile screens where users abandon sessions, optimize for dominant smartphone resolutions, and send targeted push notifications promoting workshop registration.\n* **6. Location Analytics (2m):**\n  * *Data (0.5m):* Map IP/GPS-based geographic distribution of off-campus logins and social followers across residential areas/campuses.\n  * *Tool (0.5m):* **Tweepsmap**, **Google Fusion Tables**, or **Esri**.\n  * *Action (1m):* Offer online/hybrid evening workshops for off-campus commuter clusters and run targeted campus-zone promos where app awareness is low.\n* **7. Search Engine Analytics (2m):**\n  * *Data (0.5m):* Analyze Google Search queries, internal OPAC search logs, zero-result queries (e.g., *\"how to access JSTOR\"*, *\"cara buat citation\"*), and seasonal trends.\n  * *Tool (0.5m):* **Google Trends**, **Google Search Console**, **SEMrush**, or **Moz**.\n  * *Action (1m):* Improve SEO metadata on off-campus login guides and app pages, add natural-language tags to OPAC, and schedule workshops during peak search weeks.",
      "rubric": [
        {
          "label": "Full Answer (10m)",
          "marks": 10.0
        }
      ]
    }
  ]
};
