<!-- Studio profile README. Static SVGs live in assets/; live scoreboard & snake are redrawn daily by .github/workflows/profile.yml -->

<p align="center">
  <img src="assets/hero.svg" alt="Sujal Phapale — AI Engineer and 3D Artist" width="100%"/>
</p>

<p align="center">
  <img src="assets/intro.svg" alt="Director's Note: B.Tech Computer Engineering graduate building AI/ML systems and Blender 3D worlds." width="100%"/>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/sujal-phapale-545b6a318/"><img src="assets/btn-linkedin.svg" alt="LinkedIn" width="32%"/></a>
  <a href="https://www.instagram.com/sujal.phapale/"><img src="assets/btn-instagram.svg" alt="Instagram 3D Art and Shorts" width="32%"/></a>
  <a href="https://github.com/SujalPhapale95?tab=repositories"><img src="assets/btn-repos.svg" alt="All public repositories" width="32%"/></a>
</p>

<p align="center">
  <b>SCENE OUTLINER</b>&nbsp;&nbsp;
  <a href="#user-content-timeline">Timeline</a> ·
  <a href="#user-content-nodes">Skill Graph</a> ·
  <a href="#user-content-builds">Main Builds</a> ·
  <a href="#user-content-creative">3D &amp; Lab</a> ·
  <a href="#user-content-shelf">Asset Shelf</a> ·
  <a href="#user-content-badges">Credentials</a> ·
  <a href="#user-content-pipeline">Workflow</a> ·
  <a href="#user-content-stats">Render Log</a>
</p>

<a name="timeline"></a>
<img src="assets/banner-timeline.svg" alt="01: Career Timeline" width="100%"/>

<p align="center">
  <img src="assets/timeline.svg" alt="Keyframe timeline from RAIT to open SWE and AI roles" width="100%"/>
</p>

| Keyframe | Scene | What happened there |
|:---:|---|---|
| **2022–26** | **RAIT, Navi Mumbai** | B.Tech in Computer Engineering. Focused on Python, SQL, neural networks, RAG pipelines, and networking fundamentals. |
| **2024–25** | **THE Wall** | Jr. Designer Head. Led student designers producing event visuals and mentored juniors on design tooling. |
| **Jan–May '26** | **Tata × Honeycomb (i-ON)** | ITMS field internship for NMMC. Observed, studied, and surveyed 4 Navi Mumbai junctions—documenting adaptive traffic signals, ANPR, red-light violation detection, eChallan workflows, and GIS layouts. |
| **Active** | **Solo Blender 3D Freelance** | Modeling 3D architectural exteriors, stylized character rigs, and 9:16 vertical horror animated shorts. |
| **Now** | **Next Role** | ▶ Open to entry-level **Software Developer / AI Engineer** opportunities. |

<a name="nodes"></a>
<img src="assets/banner-nodes.svg" alt="02: Skill Graph" width="100%"/>

<p align="center">
  <img src="assets/nodes.svg" alt="Shader node graph connecting AI/ML, Backend, and 3D Motion skills" width="100%"/>
</p>

I work across two tracks that reinforce each other: **practical AI engineering** (FastAPI backends, vector retrieval, local CUDA PyTorch training) and **3D visual storytelling** (Blender environments, character rigs, and programmatic video pipelines).

<a name="builds"></a>
<img src="assets/banner-builds.svg" alt="03: Flagship Builds" width="100%"/>

<p align="center">
  <a href="https://github.com/shreyassindhur/SafeSurf">
    <img src="assets/build-safesurf.svg" alt="SafeSurf AI Phishing URL Detector" width="100%"/>
  </a>
</p>

**The goal:** catch phishing URLs in real time by pairing a Deep Neural Network with live domain intelligence instead of static blocklists.

- **Model:** TensorFlow Deep Neural Network trained on lexical and structural URL patterns
- **Live signals:** FastAPI backend fetches real-time domain age, SSL certificate metadata, and WHOIS records per request
- **Delivery:** Low-latency REST API returning both classification and extracted security signals

<details>
<summary><b>🗺️ Architecture map</b></summary>

```mermaid
flowchart LR
    U[User / Client] --> API[FastAPI Backend]
    API --> LEX[URL Feature Extractor]
    API --> LIVE[Live WHOIS + SSL + Domain Age]
    LEX --> DNN[TensorFlow DNN]
    LIVE --> AGG[Risk Aggregator]
    DNN --> AGG
    AGG --> OUT[Phishing Verdict + Signals]
```

</details>

**Stack:** `Python` `TensorFlow` `FastAPI` `REST APIs` `WHOIS` `SSL`

<p align="center">
  <a href="https://github.com/SujalPhapale95/RAG-Document-Chatbot">
    <img src="assets/build-rag.svg" alt="RAG Document Chatbot" width="100%"/>
  </a>
</p>

**The goal:** let users interrogate dense PDFs in natural language with answers grounded strictly in retrieved passages.

- **Ingestion:** Chunks PDFs cleanly and encodes dense embeddings via Hugging Face models
- **Vector search:** Local ChromaDB persistence for fast similarity retrieval
- **Synthesis:** LangChain retrieval chain constraining responses to top-k matched context

<details>
<summary><b>🗺️ Architecture map</b></summary>

```mermaid
flowchart LR
    PDF[PDF Document] --> CHUNK[Text Splitter]
    CHUNK --> EMB[Hugging Face Embeddings]
    EMB --> VDB[(ChromaDB)]
    Q[User Query] --> RET[Top-K Vector Retrieval]
    VDB --> RET
    RET --> LC[LangChain Context Chain]
    LC --> ANS[Grounded Answer]
```

</details>

**Stack:** `Python` `LangChain` `ChromaDB` `Hugging Face` `Vector Embeddings`

<p align="center">
  <a href="https://github.com/SujalPhapale95?tab=repositories">
    <img src="assets/build-llm.svg" alt="LLMs from Scratch" width="100%"/>
  </a>
</p>

**The goal:** understand transformer internals below the API layer by building and training GPT-style blocks locally on CUDA.

- **Core architecture:** Tokenization, causal multi-head self-attention, layer norm, and training loops written in PyTorch
- **Local GPU setup:** Isolated `uv` environment running CUDA-accelerated PyTorch on an RTX 3060 Ti

**Stack:** `Python` `PyTorch` `CUDA` `uv` `Transformers`

<p align="center">
  <img src="assets/build-emailerss.svg" alt="emailerss AI Email Workflow SaaS" width="100%"/>
</p>

> 🔒 Active B2B SaaS build (private repository) — happy to walk through the architecture on a call.

**The goal:** design an AI-assisted B2B email workflow app without locking users into a single model provider.

- **Provider-agnostic:** Bring-your-own-key architecture across multiple LLM providers
- **Full-stack & tested:** Python API + Next.js web workspace backed by pytest, Ruff linting, TypeScript checks, and CI workflows

<details>
<summary><b>🗺️ Architecture map</b></summary>

```mermaid
flowchart LR
    WEB[Next.js Web UI] --> API[Python / FastAPI API]
    API --> ROUTER{Multi-Provider LLM Router}
    ROUTER --> P1[Provider A]
    ROUTER --> P2[Provider B]
    API --> DB[(Database + Backup Scripts)]
```

</details>

**Stack:** `Python` `FastAPI` `Next.js` `TypeScript` `Multi-Provider LLM` `pytest` `Ruff` `GitHub Actions`

<a name="creative"></a>
<img src="assets/banner-creative.svg" alt="04: 3D and Creative Lab" width="100%"/>

| Piece | Format | What it is | Tools |
|---|---|---|---|
| **WASH BAY 02** | 9:16 Horror Series | Three-part nocturnal petrol-station thriller blending 3D scenes with a programmatic video &amp; audio render pipeline. | Blender · Three.js · Remotion |
| **Architectural 3D Modeling** | Freelance 3D | Exterior campus &amp; environmental modeling built from orthographic references and clean topology. | Blender 3D |
| **Stylized Rigs &amp; Shorts** | Character 3D | Custom stickman and Roblox-proportioned character rigs built for fast vertical animation. | Blender · Rigging |
| **Interactive ASCII Motion** | Web Experiment | Zero-dependency 9:16 HTML/CSS/JS animated ASCII art cards and motion graphics. | HTML · CSS · JavaScript |

<a name="shelf"></a>
<img src="assets/banner-shelf.svg" alt="05: Asset Shelf" width="100%"/>

<p align="center">
  <img src="assets/shelf.svg" alt="Asset shelf of active tools" width="100%"/>
</p>

<details>
<summary><b>📂 Shelf breakdown</b></summary>

| Category | Tools | Where I use them |
|---|---|---|
| **AI &amp; ML** | Python, PyTorch, TensorFlow, LangChain, ChromaDB, Hugging Face | SafeSurf DNN, RAG Chatbot, local CUDA LLM training |
| **Backend &amp; Data** | FastAPI, SQL, REST APIs, JavaScript, NumPy, Pandas, uv | API services, data pipelines, `emailerss` workspace |
| **3D &amp; Creative** | Blender 3D, Three.js, Remotion, Rigging, ASCII Motion, Figma | Freelance 3D exteriors, WASH BAY 02 shorts, THE Wall design |
| **Cloud, Net &amp; Ops** | GitHub Actions, Docker, AWS Cloud Architecting, Cisco Networking, pytest, Ruff | CI pipelines, container checks, networking fundamentals |

</details>

<a name="badges"></a>
<img src="assets/banner-badges.svg" alt="06: Credentials and Milestones" width="100%"/>

<p align="center">
  <img src="assets/badges.svg" alt="Eight verified credentials and milestones" width="100%"/>
</p>

- **AWS Academy Graduate** — Cloud Architecting
- **Alteryx** — Machine Learning Fundamentals
- **Cisco Networking** — [Introduction to Cybersecurity (Credly Badge)](https://www.credly.com/badges/98c31879-c10f-4f83-8d03-1472e025cf86/public_url)

<a name="pipeline"></a>
<img src="assets/banner-pipeline.svg" alt="07: How I Work" width="100%"/>

<p align="center">
  <img src="assets/pipeline.svg" alt="Studio workflow pipeline: Audit, Core, Open, Craft" width="100%"/>
</p>

- **Audit before running.** I inspect third-party repos, scripts, and dependencies before executing them locally.
- **Build the layer below.** Implementing attention and training loops from scratch in PyTorch makes debugging real AI apps far easier.
- **No single-vendor lock-in.** AI APIs change fast—I structure LLM backends so providers can be swapped cleanly.
- **Code meets visual craft.** Clean architecture gets the app working; thoughtful UI and motion make people remember it.

<a name="stats"></a>
<img src="assets/banner-stats.svg" alt="08: Render Log and Activity" width="100%"/>

<p align="center">
  <img src="https://raw.githubusercontent.com/SujalPhapale95/SujalPhapale95/output/scoreboard.svg" alt="Live GitHub telemetry scoreboard" width="100%"/>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SujalPhapale95/SujalPhapale95/output/snake-dark.svg"/>
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SujalPhapale95/SujalPhapale95/output/snake.svg"/>
    <img alt="Contribution graph snake" src="https://raw.githubusercontent.com/SujalPhapale95/SujalPhapale95/output/snake.svg" width="100%"/>
  </picture>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/sujal-phapale-545b6a318/"><img src="assets/footer-cta.svg" alt="Render Complete — Let's Build" width="100%"/></a>
</p>

<p align="center"><sub>Open to entry-level Software Developer &amp; AI Engineer roles · All SVGs generated via Python and synced daily with GitHub Actions</sub></p>
