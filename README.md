<h1 align="center">Deepak Dev Panwar</h1>
<h3 align="center">Senior Software Engineer at Rakuten | Tokyo, Japan</h3>

<p align="center">
  <a href="https://www.deepakdevp.dev/"><img src="https://img.shields.io/badge/Portfolio-deepakdevp.dev-cyan?style=flat-square&logo=vercel"></a>
  <a href="https://www.linkedin.com/in/deepak-dev-panwar-166187135/"><img src="https://img.shields.io/badge/LinkedIn-Deepak%20Dev%20Panwar-blue?style=flat-square&logo=linkedin"></a>
  <a href="mailto:deepakdevp@gmail.com"><img src="https://img.shields.io/badge/Email-deepakdevp%40gmail.com-red?style=flat-square&logo=gmail"></a>
  <a href="https://github.com/deepakdevp"><img src="https://img.shields.io/badge/GitHub-deepakdevp-black?style=flat-square&logo=github"></a>
</p>

---

Senior Software Engineer at Rakuten in Tokyo, working on the merchant side of Rakuten Ichiba, one of Japan's largest online marketplaces. 6+ years owning end-to-end product delivery across marketplaces and AI products. Previously at Medikabazaar (B2B healthcare marketplace, 400K+ products, 50K+ hospitals): led a 5-engineer squad across React/TypeScript frontends, Python/Node.js microservices, and AI adoption, and shipped a design system adopted by 12 teams, SSO serving 8+ platforms, fintech microservices automating 80% of invoicing, and agentic workflows that cut vendor onboarding 90%.

---

## Open Source: Top External Contributor to OpenViking by ByteDance

<table>
<tr>
<td width="70%">

**[OpenViking](https://github.com/volcengine/OpenViking)** by ByteDance (TikTok) &mdash; 21K+ stars, 1.5K+ forks

Open-source AI context database for agent memory, resources, and skills management. **Top external contributor with 10 merged PRs** across multiple subsystems:

- **Embedding infrastructure** &mdash; chunked vectorization for long memories, Jina model dimension fixes
- **Concurrency & reliability** &mdash; circuit breaker for API retry storms, distributed path locking to prevent race conditions, async commit fixes
- **Semantic pipeline** &mdash; budget-guarded summarization, memory queue stall fix
- **Content parsing** &mdash; filename collision prevention, VLM backend parameter scoping

Focus areas: backend reliability, distributed systems correctness, and embeddings pipeline.

</td>
<td width="30%" align="center">

[![OpenViking](https://img.shields.io/github/stars/volcengine/OpenViking?style=for-the-badge&logo=github&label=Stars)](https://github.com/volcengine/OpenViking)

[![PRs](https://img.shields.io/badge/Merged%20PRs-10-green?style=for-the-badge)](https://github.com/volcengine/OpenViking/pulls?q=is%3Apr+author%3Adeepakdevp+is%3Amerged)

[![Contributor](https://img.shields.io/badge/Top%20External-Contributor-blue?style=for-the-badge)](https://github.com/volcengine/OpenViking/graphs/contributors)

</td>
</tr>
</table>

---

## Technical Skills

| Category | Technologies |
|---|---|
| **Backend** | Python (Django, FastAPI), Node.js, RESTful API Design, Microservices Architecture, WebSockets |
| **Frontend** | JavaScript, TypeScript, React, Next.js, Micro-frontend Architecture, Responsive Design, Storybook |
| **Databases** | PostgreSQL, Redis, MongoDB, Elasticsearch |
| **Cloud & DevOps** | AWS, Docker, Jenkins, New Relic (APM), Kafka, Mixpanel |
| **AI/ML & LLMs** | LangChain, LangGraph, RAG Architecture, Agentic AI Workflows, Prompt Engineering, Vector Databases, Claude Code, Codex, Cursor AI |
| **Testing & Tooling** | Jest, Pytest, Playwright, Unit/Integration/E2E Testing, Git, JIRA, Agile/Scrum |

---

## Experience

### Senior Software Engineer &mdash; [Rakuten](https://global.rakuten.com/corp/) (E-commerce) <sub>Jun 2026 &ndash; Present &middot; Tokyo, Japan</sub>

*Rakuten Ichiba &mdash; one of Japan's largest online marketplaces*

- Merchant-side engineering for Rakuten Ichiba

### SDE 2 &mdash; [Medikabazaar](https://www.medikabazaar.com/) (Healthcare) <sub>Apr 2022 &ndash; Jun 2026 &middot; India</sub>

*India's largest B2B healthcare procurement marketplace &mdash; 400K+ medical products, 50K+ hospitals, 13K+ suppliers (Series D)*

- Designed centralized User Access Management with SSO/OpenID Connect serving 8+ platforms; reduced login tickets by 40%
- Led MBARC marketplace development (4-engineer team): React/Django web suite + 2 Ionic mobile apps with offline-first architecture; 90% field adoption
- Led company-wide AI adoption: LLM integration standards (OpenAI, Claude API, Gemini), RAG patterns, MCP server design, agentic workflow guidelines; adopted across 5+ product teams
- Built agentic document validation pipeline for vendor onboarding: AI agent autonomously verifies documents; reduced onboarding time by 90%
- Built internal RAG system over product specs and supplier FAQs; reduced CS ticket resolution time by 40%
- Built fintech microservices (AP, Invoicing, Payment Workflows); automated 80% of manual invoicing
- Led a 5-engineer squad: system architecture, code reviews, mentoring, CTO office collaboration
- Architected React Design System as NPM package with Storybook/Chromatic; adopted by 12 teams, cutting frontend dev cycles by 50%
- Built CI/CD pipelines via Jenkins on AWS; production monitoring with New Relic APM

<sub>Tech: React, TypeScript, Django, FastAPI, Node.js, PostgreSQL, Redis, Kafka, AWS, Docker, Jenkins, New Relic</sub>

### Software Engineer &mdash; [DrishteAI](https://www.drishte.ai/) (AI Adtech) <sub>Jul 2020 &ndash; Feb 2022</sub>

*AI-powered offline advertising platform on edge devices*

- Architected end-to-end offline ad platform on NVIDIA Jetson Nano edge devices; served 5+ enterprise clients including major FMCG brands
- Led 3-person web team; built SPA dashboards, annotation tools, and campaign management portals with React/Django
- Built high-performance custom video player with JavaScript, WebSockets, and Django; optimized for low-latency real-time streaming
- Developed Upasthiti: facial recognition attendance system with ML models; deployed for 5+ enterprise clients
- Managed AWS deployments with Docker/Nginx; automated testing with Jest and CI/CD pipelines
- Built Python automation tools for campaign management; reduced manual operations by 60%

<sub>Tech: React, JavaScript, Django, PostgreSQL, WebSockets, AWS, Docker, Nginx, Jest</sub>

---

## Projects

### AI/ML & Agentic AI

| Project | Description | Tech | Status |
|---|---|---|---|
| **[job-hunter](https://github.com/deepakdevp/job-hunter)** | AI-powered job search pipeline: discover, score, evaluate (6-block analysis), tailor resumes, auto-apply via browser automation, web dashboard | Python, FastAPI, SQLite, Playwright, LLM abstraction (Gemini/Claude/OpenAI) | Public |
| **[travorier](https://github.com/deepakdevp/travorier)** | Crowdsourced logistics platform connecting travelers with package senders | TypeScript, React Native, FastAPI, Supabase | Private |
| **[localradar](https://github.com/deepakdevp/localradar)** | AI-powered competitive intelligence for local businesses &mdash; monitor competitor Google reviews, ratings, and activity | TypeScript | Private |
| **[genai-job-recommender-mcp](https://github.com/deepakdevp/genai-job-recommender-mcp)** | MCP server for GenAI-powered job recommendation and resume analysis | Python | Public |
| **[ai-health-assistant-langchain](https://github.com/deepakdevp/ai-health-assistant-langchain)** | Medical Q&A using RAG with LangChain | Python, Jupyter | Public |

### Developer Tools & Open Source

| Project | Description | Tech | Status |
|---|---|---|---|
| **[OpenViking](https://github.com/deepakdevp/OpenViking)** | Fork of ByteDance's AI context database &mdash; **top external contributor (10 merged PRs)** | Python | Public |
| **[claude-code-skills](https://github.com/deepakdevp/claude-code-skills)** | Curated Claude Code skills library &mdash; 41 high-value skills from ~92 originals | Python | Public |
| **[one-shot](https://github.com/deepakdevp/one-shot)** | One prompt, one fully-built product &mdash; turns Claude Code into a full product team | Shell | Public |
| **[claude-fullstack-production-guide](https://github.com/deepakdevp/claude-fullstack-production-guide)** | Engineering playbook for production full-stack apps with Claude Code | Dockerfile | Public |
| **[get-shit-done](https://github.com/deepakdevp/get-shit-done)** | Meta-prompting and spec-driven development system for Claude Code | JavaScript | Public |
| **[pydantic-ai](https://github.com/deepakdevp/pydantic-ai)** | Fork of GenAI Agent Framework, the Pydantic way | Python | Public |
| **[adk-python](https://github.com/deepakdevp/adk-python)** | Fork of Google's Agent Development Kit for Python | Python | Public |
| **[AutoGPT](https://github.com/deepakdevp/AutoGPT)** | Fork of AutoGPT &mdash; accessible AI agent platform | Python | Public |

### Web Applications

| Project | Description | Tech | Status |
|---|---|---|---|
| **[restro-oms-qr-ordering](https://github.com/deepakdevp/restro-oms-qr-ordering)** | Restaurant order management system with QR-based ordering | TypeScript | Private |
| **[sanya-dance-studio](https://github.com/deepakdevp/sanya-dance-studio-professional-website)** | Professional website for a dance studio | TypeScript | Private |
| **[mission-control](https://github.com/deepakdevp/mission-control)** | Project management and control dashboard | TypeScript | Public |
| **[drapnr](https://github.com/deepakdevp/drapnr)** | Web application | TypeScript | Public |
| **[stounge](https://github.com/deepakdevp/stounge)** | Web application | TypeScript | Public |
| **[Peralert](https://github.com/deepakdevp/Peralert)** | Personal WhatsApp alert system | TypeScript | Public |
| **[Gaze](https://github.com/deepakdevp/Gaze)** | Computer vision application | Python | Public |
| **[deepakdevp-portfolio](https://github.com/deepakdevp/deepakdevp-portfolio)** | Personal portfolio website | MDX | Public |

---

## Education

**B.Tech, Computer Science & Engineering (AI/ML Specialization)** &mdash; Bennett University (Times Group), 2016&ndash;2020

---

## Languages

- **English:** Professional / Business-level fluency
- **Japanese:** Basic (actively learning, preparing for JLPT N5)

---

## GitHub Stats

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=deepakdevp&show_icons=true&theme=react&hide_border=true&bg_color=0D1117&title_color=58A6FF&icon_color=58A6FF&text_color=C9D1D9" width="48%"/>
  <img src="https://github-readme-streak-stats.herokuapp.com/?user=deepakdevp&theme=react&hide_border=true&background=0D1117&stroke=58A6FF&ring=58A6FF&fire=58A6FF&currStreakLabel=58A6FF" width="48%"/>
</p>

---

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=deepakdevp&label=Profile%20views&color=0e75b6&style=flat" />
</p>

<p align="center"><i>Based in Tokyo, Japan</i></p>
