<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" width="100%" alt="Deepak Dev Panwar, Senior Software Engineer at Rakuten. Career so far: Hyderabad (DrishteAI, 2020 to 2022), Gurugram (Medikabazaar, 2022 to 2026), Tokyo (Rakuten, since 2026).">
</picture>

I'm a senior software engineer at Rakuten in Tokyo, where I work on the merchant side of Rakuten Ichiba, one of Japan's largest online marketplaces. Before Tokyo I spent four years at Medikabazaar, a B2B healthcare marketplace in India, leading a five-engineer squad and putting AI into production. Outside work I build agent tooling and contribute to open source.

<p>
  <a href="https://www.deepakdevp.dev/"><img alt="Portfolio: deepakdevp.dev" src="https://img.shields.io/badge/Portfolio-deepakdevp.dev-3346c2?style=flat-square&labelColor=24292f"></a>
  <a href="https://www.linkedin.com/in/deepak-dev-panwar-166187135/"><img alt="LinkedIn: Deepak Dev Panwar" src="https://img.shields.io/badge/LinkedIn-Deepak%20Dev%20Panwar-3346c2?style=flat-square&labelColor=24292f"></a>
  <a href="mailto:deepakdevp@gmail.com"><img alt="Email: deepakdevp@gmail.com" src="https://img.shields.io/badge/Email-deepakdevp%40gmail.com-3346c2?style=flat-square&labelColor=24292f"></a>
</p>

## Experience

**Senior Software Engineer, [Rakuten](https://global.rakuten.com/corp/)**<br>
<sub>June 2026 to present, Tokyo, Japan</sub>

Merchant-side engineering for Rakuten Ichiba, one of Japan's largest online marketplaces.

**SDE 2, [Medikabazaar](https://www.medikabazaar.com/)**<br>
<sub>April 2022 to June 2026, India</sub>

India's largest B2B healthcare procurement marketplace: 400K+ medical products, 50K+ hospitals, 13K+ suppliers. I led a five-engineer squad and the company's AI adoption.

<details>
<summary>What I shipped at Medikabazaar</summary>

- Designed centralized User Access Management with SSO/OpenID Connect serving 8+ platforms; reduced login tickets by 40%
- Led MBARC marketplace development (4-engineer team): React/Django web suite and 2 Ionic mobile apps with offline-first architecture; 90% field adoption
- Led company-wide AI adoption: LLM integration standards (OpenAI, Claude API, Gemini), RAG patterns, MCP server design, agentic workflow guidelines; adopted across 5+ product teams
- Built an agentic document validation pipeline for vendor onboarding, where an AI agent verifies documents on its own; reduced onboarding time by 90%
- Built an internal RAG system over product specs and supplier FAQs; reduced support ticket resolution time by 40%
- Built fintech microservices (accounts payable, invoicing, payment workflows); automated 80% of manual invoicing
- Led a 5-engineer squad: system architecture, code reviews, mentoring, CTO office collaboration
- Architected a React design system as an NPM package with Storybook/Chromatic; adopted by 12 teams, cutting frontend dev cycles by 50%
- Built CI/CD pipelines with Jenkins on AWS; production monitoring with New Relic APM

<sub>React, TypeScript, Django, FastAPI, Node.js, PostgreSQL, Redis, Kafka, AWS, Docker, Jenkins, New Relic</sub>

</details>

**Software Engineer, [DrishteAI](https://www.drishte.ai/)**<br>
<sub>July 2020 to February 2022, India</sub>

AI-powered offline advertising on edge devices. I led the three-person web team.

<details>
<summary>What I shipped at DrishteAI</summary>

- Architected an end-to-end offline ad platform on NVIDIA Jetson Nano edge devices; served 5+ enterprise clients including major FMCG brands
- Led a 3-person web team; built SPA dashboards, annotation tools, and campaign management portals with React/Django
- Built a high-performance custom video player with JavaScript, WebSockets, and Django, optimized for low-latency real-time streaming
- Developed Upasthiti, a facial recognition attendance system with ML models; deployed for 5+ enterprise clients
- Managed AWS deployments with Docker/Nginx; automated testing with Jest and CI/CD pipelines
- Built Python automation tools for campaign management; reduced manual operations by 60%

<sub>React, JavaScript, Django, PostgreSQL, WebSockets, AWS, Docker, Nginx, Jest</sub>

</details>

## Open source

I have 10 merged pull requests in **[OpenViking](https://github.com/volcengine/OpenViking)**, ByteDance's open-source context database for AI agents.

| Area | What I changed |
|---|---|
| Embeddings | Chunked vectorization for long memories, and Jina model dimension fixes |
| Reliability | A circuit breaker for API retry storms, distributed path locking to prevent race conditions, and async commit fixes |
| Semantic pipeline | Budget-guarded summarization, and a fix for a stalled memory queue |
| Content parsing | Filename collision prevention, and VLM backend parameter scoping |

[See all 10 pull requests](https://github.com/volcengine/OpenViking/pulls?q=is%3Apr+author%3Adeepakdevp+is%3Amerged). I have also contributed to [pydantic-ai](https://github.com/pydantic/pydantic-ai/pull/4718) (Temporal install docs) and [get-shit-done](https://github.com/gsd-build/get-shit-done/pull/961) (a knowledge base for resolved debug sessions).

## Projects

<table>
<tr>
<td width="50%" valign="top">

**[Travorier](https://www.deepakdevp.dev/work/travorier)**<br>
Crowdsourced logistics: travelers with spare luggage space carry packages for people who need to send them.<br>
<sub>TypeScript, React Native, FastAPI, Supabase</sub>

</td>
<td width="50%" valign="top">

**[job-hunter](https://github.com/deepakdevp/job-hunter)**<br>
An AI job-search pipeline that finds and scores roles, tailors resumes, and applies through browser automation.<br>
<sub>Python, FastAPI, SQLite, Playwright</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

**[genai-job-recommender-mcp](https://github.com/deepakdevp/genai-job-recommender-mcp)**<br>
An MCP server for job recommendations and resume analysis.<br>
<sub>Python</sub>

</td>
<td width="50%" valign="top">

**[ai-health-assistant-langchain](https://github.com/deepakdevp/ai-health-assistant-langchain)**<br>
Medical Q&A built on retrieval-augmented generation.<br>
<sub>Python, LangChain</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

**[claude-code-skills](https://github.com/deepakdevp/claude-code-skills)**<br>
41 Claude Code skills, audited and deduplicated from about 92 originals.<br>
<sub>Python</sub>

</td>
<td width="50%" valign="top">

**[one-shot](https://github.com/deepakdevp/one-shot)**<br>
A prompt system that takes Claude Code from one idea to a fully built product.<br>
<sub>Shell</sub>

</td>
</tr>
</table>

<details>
<summary>More projects</summary>

- **[claude-fullstack-production-guide](https://github.com/deepakdevp/claude-fullstack-production-guide)**: an engineering playbook for production full-stack apps with Claude Code
- **[yt-transcript](https://github.com/deepakdevp/yt-transcript)**: paste a YouTube link and get the transcript, with an optional summary from the Claude CLI
- **[mission-control](https://github.com/deepakdevp/mission-control)**: a project management dashboard
- **[Peralert](https://github.com/deepakdevp/Peralert)**: a personal WhatsApp alert system
- **LocalRadar** (private): competitor monitoring for local businesses, covering Google reviews, ratings, and activity
- **[deepakdevp-portfolio](https://github.com/deepakdevp/deepakdevp-portfolio)**: the code behind [deepakdevp.dev](https://www.deepakdevp.dev/)

</details>

## Stack

| Area | Tools |
|---|---|
| Frontend | TypeScript, React, Next.js, micro-frontends, Storybook |
| Backend | Python (Django, FastAPI), Node.js, REST APIs, microservices, WebSockets |
| AI | LangChain, LangGraph, RAG, agentic workflows, MCP servers, vector databases |
| Data | PostgreSQL, Redis, MongoDB, Elasticsearch, Kafka |
| Cloud and tooling | AWS, Docker, Jenkins, New Relic, Jest, Pytest, Playwright |

## Background

- **Education:** B.Tech in Computer Science and Engineering (AI/ML specialization), Bennett University, 2016 to 2020
- **Languages:** English (professional), Japanese (basic, studying for JLPT N5)
