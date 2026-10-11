# Chapter 7: The Seven Layers of Social Media Analytics

> **Course:** Digital Reference and Information Analytics (IML302)  
> **CLO Alignment:** CLO2 & CLO3 (Explain & Analyse social media analytics layers in digital reference)  
> **Key Reference:** Khan, G. F. (2015), Chapters 2–9  

---

## 7.1 Overview of the Seven Layers Framework

G. F. Khan (2015) conceptualized that social media is not a monolithic data source, but a multifaceted ecosystem consisting of **seven distinct layers of data**. Each layer reveals different dimensions of human behavior and information-seeking patterns.

```
       G. F. KHAN'S SEVEN LAYERS OF SOCIAL MEDIA ANALYTICS
┌─────────────────────────────────────────────────────────────┐
│ 1. Text Analytics       ── Words, Sentiments, Topics        │
│ 2. Action Analytics     ── Likes, Shares, Clicks, Mentions  │
│ 3. Network Analytics    ── Social Ties, Influencers, Nodes  │
│ 4. Mobile / Apps Layer  ── Smartphone Usage, App Reviews    │
│ 5. Hyperlink Analytics  ── Web Citations, Referral Links    │
│ 6. Search Engine Layer  ── Keywords, Discovery Logs, Trends │
│ 7. Location Analytics   ── Spatial Data, Geotags, Check-ins │
└─────────────────────────────────────────────────────────────┘
```

---

## 7.2 In-Depth Breakdown of Each Analytics Layer

### Layer 1: Text Analytics
* **Focus:** Extracting structured meaning, topics, and emotional tone from unstructured textual content (comments, reviews, virtual reference transcripts, forum discussions).
* **Techniques:**
  * **Natural Language Processing (NLP):** Tokenization, stemming, lemmatization, stop-word removal.
  * **Sentiment Analysis:** Classifying text into *Positive*, *Neutral*, or *Negative* polarity.
  * **Topic Modeling / Word Clouds:** Identifying the most prominent recurring themes (e.g., using Voyant Tools or LDA algorithms).
* **Library Application:** Diagnosing student confusion over database authentication, exam paper repository access, and reference desk hours.

### Layer 2: Action Analytics
* **Focus:** Analyzing user actions, interactive behaviors, and engagement volume on social platforms.
* **Core Metrics:**
  * Likes, Dislikes, Reactions (Heart, Care, Angry).
  * Shares / Retweets / Reposts (Content virality and diffusion).
  * Comments, Replies, and Mentions.
  * Clicks on embedded resource links.
* **Formulas:**
  $$\text{Engagement Rate} = \frac{\text{Interactions (Likes + Shares + Comments)}}{\text{Impressions / Followers}} \times 100\%$$
* **Library Application:** Evaluating whether infographic tips vs. short-form video demonstrations (TikTok/Reels) generate higher engagement for library workshops.

### Layer 3: Network Analytics
* **Focus:** Examining the structural patterns of social networks using graph theory and **Social Network Analysis (SNA)**.
* **Key Network Concepts:**
  * **Nodes (Vertices):** Individual entities (patrons, librarians, student clubs).
  * **Ties (Edges):** Relationships or interactions between nodes (follows, mentions, retweets).
* **Centrality Metrics:**
  * **Degree Centrality:** Number of direct connections a node has (Popularity).
  * **Betweenness Centrality:** How often a node sits on the shortest path between other nodes (Bridge / Broker role).
  * **Closeness Centrality:** How close a node is to all other nodes (Speed of information diffusion).
* **Library Application:** Identifying key student club leaders (high betweenness) to act as digital library ambassadors.

### Layer 4: Mobile & Apps Analytics
* **Focus:** Measuring user behavior and technical performance across mobile applications and mobile web browsers.
* **Metrics:** Downloads, active daily/monthly users (DAU/MAU), session length, operating system distribution (Android vs. iOS), app store reviews.
* **Library Application:** Assessing patron usage of the mobile OPAC app (e.g., UiTM Mobile Library app), mobile responsiveness of LibGuides, and response latency on WhatsApp reference.

### Layer 5: Hyperlink Analytics
* **Focus:** Mapping the web of hyperlinks connecting websites, digital repositories, and social platforms.
* **Techniques:**
  * **Inbound Links (Backlinks):** Links from external sites pointing to the library portal (Measures authority & web impact).
  * **Outbound Links:** Links on the library portal directing patrons to external databases and resources.
  * **Co-link Analysis:** Identifying websites frequently linked together.
* **Library Application:** Diagnosing broken redirect links in social media bio linktrees that prevent students from reaching database proxy portals.

### Layer 6: Search Engine Analytics
* **Focus:** Analyzing search queries, keyword trends, and user discovery behaviors on external search engines (Google) and internal library discovery systems.
* **Tools:** Google Trends, Google Search Console, OPAC search logs.
* **Key Metrics:** Search query volume, zero-result searches, click-through rate (CTR), search keywords leading to library LibGuides.
* **Library Application:** Discovering that students search with colloquial phrasing (*"cara buat citation"*), prompting librarians to add natural language metadata to OPAC records.

### Layer 7: Location & Spatial Analytics
* **Focus:** Analyzing spatial and geographic data associated with social interactions.
* **Data Sources:** GPS geotags, social media check-ins, IP address geolocation, campus building tags.
* **Library Application:** Mapping where off-campus and on-campus students are located when submitting virtual reference questions, guiding branch library resource allocations.

---

## 💡 Key Exam Takeaways & Tips

> [!TIP]
> * You MUST memorize all **Seven Layers** in order.
> * Master the definitions of **Degree Centrality** vs. **Betweenness Centrality**.
> * Know which software tools belong to which layer (Voyant Tools = Layer 1 Text; Gephi/NodeXL = Layer 3 Network; Google Trends = Layer 6 Search).
