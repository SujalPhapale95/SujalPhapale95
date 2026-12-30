<!-- Collector's Edition Animated Nautical Blueprint Zine (v2) for Sujal Phapale. Art lives in assets/; daily logbook & snake are stamped by .github/workflows/blueprint.yml -->

<p align="center">
  <img src="assets/hero.svg" alt="Animated architectural cross-section blueprint of a coastal lighthouse with volumetric Fresnel beams, drifting light motes, and rotating drafting dials" width="100%"/>
</p>

<p align="center">
  <img src="assets/title-block.svg" alt="Sujal Phapale — AI/ML Engineer, FastAPI Developer, and Blender 3D Artist" width="100%"/>
</p>

<p align="center">
  <a href="mailto:sujalphapale95@gmail.com"><img src="assets/btn-email.svg" alt="Email Sujal Phapale" width="24%"/></a>
  <a href="https://www.linkedin.com/in/sujal-phapale-545b6a318/"><img src="assets/btn-linkedin.svg" alt="LinkedIn" width="24%"/></a>
  <a href="https://www.instagram.com/sujal.phapale/"><img src="assets/btn-instagram.svg" alt="Instagram 3D Work" width="24%"/></a>
  <a href="https://github.com/SujalPhapale95?tab=repositories"><img src="assets/btn-repos.svg" alt="All Public Repositories" width="24%"/></a>
</p>

<p align="center">
  <b>FOLIO INDEX</b> &nbsp;·&nbsp;
  <a href="#user-content-section">01 Section</a> ·
  <a href="#user-content-plates">02 Projects</a> ·
  <a href="#user-content-circuit">03 Architecture</a> ·
  <a href="#user-content-atelier">04 3D Atelier</a> ·
  <a href="#user-content-itms">05 ITMS Survey</a> ·
  <a href="#user-content-chart">06 Career Chart</a> ·
  <a href="#user-content-instruments">07 Instruments</a> ·
  <a href="#user-content-stamps">08 Stamps</a> ·
  <a href="#user-content-compass">09 Compass</a> ·
  <a href="#user-content-logbook">10 Logbook</a>
</p>

<p align="center"><img src="assets/divider.svg" alt="Nautical compass divider" width="100%"/></p>

<a name="section"></a>
<p align="center">
  <img src="assets/cross-section.svg" alt="Sheet 01: Animated 4-floor architectural cross-section of a lighthouse mapping Sujal Phapale's AI, Backend, 3D, and Cloud craft" width="100%"/>
</p>

<a name="plates"></a>
<p align="center">
  <img src="assets/blueprints-work.svg" alt="Sheet 02: Animated engineering specification plates for SafeSurf, RAG Document Chatbot, Quote Copilot (emailerss), and LLMs from Scratch" width="100%"/>
</p>

* **[SafeSurf](https://github.com/shreyassindhur/SafeSurf)** *(Plate A · Public)* — Real-time phishing URL detector pairing a TensorFlow Deep Neural Network with live WHOIS, SSL certificate metadata, and domain-age inspection via FastAPI.
* **[RAG Document Chatbot](https://github.com/SujalPhapale95/RAG-Document-Chatbot)** *(Plate B · Public)* — Context-grounded PDF Q&A assistant using semantic chunking, Hugging Face embeddings, ChromaDB vector search, and LangChain retrieval.
* **Quote Copilot (`emailerss`)** *(Plate C · Private SaaS)* — Multi-provider B2B quote intake and AI email workflow platform designed with a BYOK router so teams aren't locked into a single LLM vendor; built on FastAPI, PostgreSQL with Alembic, embeddings, Next.js/TypeScript, and 114 passing tests. *(Happy to walk through the architecture on a call.)*
* **LLMs from Scratch** *(Plate D · Deep Learning)* — Ground-up PyTorch implementation of tokenization, causal multi-head self-attention, and transformer training loops managed via `uv`.
* **CrimeRate AI** *(ML Analytics)* — Predictive analytics web app forecasting and comparing crime rate trends across major Indian cities using Python and Pandas.

<a name="circuit"></a>
<p align="center">
  <img src="assets/system-blueprint.svg" alt="Sheet 03: End-to-End AI and Backend Production Circuit Blueprint with animated data packets" width="100%"/>
</p>

<details>
<summary><b>📐 Expand Detailed Mermaid System Schematics (SafeSurf · RAG Chatbot · Quote Copilot)</b></summary>

**Plate A — SafeSurf**
```mermaid
flowchart LR
    U[Client] --> API[FastAPI Backend]
    API --> LEX[URL Feature Extractor]
    API --> LIVE[Live WHOIS + SSL + Domain Age]
    LEX --> DNN[TensorFlow DNN]
    LIVE --> SCORE[Risk Scoring]
    DNN --> SCORE
    SCORE --> RES[Verdict + Signals]
```

**Plate B — RAG Document Chatbot**
```mermaid
flowchart LR
    PDF[PDF Upload] --> SPLIT[Semantic Splitter]
    SPLIT --> EMB[Hugging Face Embeddings]
    EMB --> DB[(ChromaDB)]
    Q[Query] --> RET[Top-K Retrieval]
    DB --> RET
    RET --> LC[LangChain Prompt]
    LC --> ANS[Grounded Answer]
```

**Plate C — Quote Copilot (emailerss)**
```mermaid
flowchart LR
    WEB[Next.js / TypeScript UI] --> API[FastAPI Backend]
    API --> ROUTER{Multi-Provider BYOK Router}
    ROUTER --> P1[Provider A]
    ROUTER --> P2[Provider B]
    API --> DB[(PostgreSQL + Alembic)]
```

</details>

<p align="center"><img src="assets/divider.svg" alt="Nautical compass divider" width="100%"/></p>

<a name="atelier"></a>
<p align="center">
  <img src="assets/blender-atelier.svg" alt="Sheet 04: Blender 3D Atelier showing orthographic campus modeling, wireframe-to-shaded wipe, and animated armature rigging" width="100%"/>
</p>

<a name="itms"></a>
<p align="center">
  <img src="assets/field-study-itms.svg" alt="Sheet 05: NMMC ITMS 4-Junction Urban Traffic Field Survey Blueprint with animated signals and ANPR cones" width="100%"/>
</p>

<a name="chart"></a>
<p align="center">
  <img src="assets/voyage-chart.svg" alt="Sheet 06: Animated hydrographic survey chart mapping Sujal Phapale's career from RAIT to open SWE and AI roles" width="100%"/>
</p>

| Waypoint | Period | Record |
|---|:---:|---|
| **01 · RAIT, Navi Mumbai** | 2022–26 | B.Tech in Computer Engineering (D. Y. Patil Deemed to be University). Core focus on Python, SQL, deep learning, RAG pipelines, and networking. |
| **02 · Blender Workshop Instructor** | Mar 2024 | Conducted a two-day hands-on 3D modeling & animation workshop for 50–80 students at DYPU RAIT. |
| **03 · THE Wall** | 2024–25 | Jr. Designer Head. Directed student designers producing event visuals and mentored juniors on design tooling. |
| **04 · Honeycomb Telnet (i-ON) · Tata × NMMC** | Jan–May '26 | ITMS field internship. Observed, studied, and surveyed four Navi Mumbai junctions—documenting adaptive signals, ANPR, red-light violation detection, eChallan workflows, GIS layouts, and feasibility. |
| **05 · Open Harbor** | Active | Solo Blender 3D freelance · Open to entry-level **Software Developer & AI Engineer** roles. |

<p align="center"><img src="assets/divider.svg" alt="Nautical compass divider" width="100%"/></p>

<a name="instruments"></a>
<p align="center">
  <img src="assets/instruments.svg" alt="Sheet 07: Prussian blue instrument index of 20 tools and 3 verified credentials" width="100%"/>
</p>

* **AWS Academy Graduate** — Cloud Architecting
* **Alteryx** — Machine Learning Fundamentals
* **Cisco Networking** — [Introduction to Cybersecurity (Verified Credly Badge)](https://www.credly.com/badges/98c31879-c10f-4f83-8d03-1472e025cf86/public_url)

<a name="stamps"></a>
<p align="center">
  <img src="assets/achievements-stamps.svg" alt="Sheet 08: Collector's Harbor Stamps featuring 8 perforated archival milestone seals" width="100%"/>
</p>

<a name="compass"></a>
<p align="center">
  <img src="assets/principles-compass.svg" alt="Sheet 09: Animated Drafting Compass illustrating Sujal Phapale's four cardinal engineering principles" width="100%"/>
</p>

<a name="logbook"></a>
<p align="center">
  <img src="https://raw.githubusercontent.com/SujalPhapale95/SujalPhapale95/output/logbook.svg" alt="Sheet 10: Daily ink-stamped Harbor Logbook live GitHub metrics" width="100%"/>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SujalPhapale95/SujalPhapale95/output/snake-dark.svg"/>
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SujalPhapale95/SujalPhapale95/output/snake.svg"/>
    <img alt="Prussian blue and terracotta contribution snake" src="https://raw.githubusercontent.com/SujalPhapale95/SujalPhapale95/output/snake.svg" width="100%"/>
  </picture>
</p>

<p align="center">
  <a href="mailto:sujalphapale95@gmail.com"><img src="assets/colophon.svg" alt="Animated Colophon — click to email sujalphapale95@gmail.com" width="100%"/></a>
</p>

<p align="center"><sub>Nautical Blueprint Zine · Edition 02 · Animated Prussian blue &amp; terracotta drafting sheets synced daily with GitHub Actions</sub></p>
