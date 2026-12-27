# Docusaurus Technical Documentation Portfolio (`my-docs`)

Welcome to my **Docs-as-Code** technical documentation portal, built with **Docusaurus (Markdown/MDX)** and managed through **Git & GitHub** workflows (branching, commits, and Pull Requests).

*Note: Too hurry to take a look at all my work? 🤖 **Try Gem - My Live Bilingual RAG Research Chatbot:** **[HERE](https://khoa-research-rag.streamlit.app)** *(Powered by Gemini Embeddings + Cosine Similarity + Gemini 3.5 Flash-Lite, deployed on Streamlit Cloud)*. He is my assistant. You can ask him for information about my 5G and AI Research Paper, as well as my IT NAVI's past work, in Vietnamese or English, as you prefer.

## What Is Inside This Repository?

1. **Sample Bilingual REST API Guides (Mock Endpoints — Portfolio Samples):**
   * **[5G & AI GPU Cloud API Guide](./docs/gpu-api.md)** — Sample mock-endpoint guide demonstrating JSON payloads, Bearer token warnings, and runnable `cURL` & Python (`requests`) snippets.
   * **[User Login API Guide](./docs/login-guide.md)** — Sample authentication reference with `200 OK` / `401` JSON responses and `cURL` usage.
   * *Companion Live OpenAPI 3.0 / Swagger UI Demo:* **[View Live Swagger UI](https://khoadinh1629.github.io/-technical-writing-portfolio/)**

2. **12 Vietnamese Developer Guides (IT NAVI Archive — Migrated to Docs-as-Code):**
   * Originally authored in **2020** (in Google Docs / Microsoft Word) during my freelance collaboration as a Technical Content Writer for **IT NAVI**, and recently converted into **Markdown (`.md`) & Docusaurus** format to provide a cleaner reading structure, syntax-highlighted CLI/code blocks, and Git version control:
     * **Cloud & Databases:** [Microsoft Azure](./docs/The_azure_guide/) · [SQL](./docs/The_sql_guide/) · [SharePoint](./docs/The_sharedpoint_guide/)
     * **Backend & Web Frameworks:** [.NET Core](./docs/The_netcore_guide/) · [MVC Architecture](./docs/The_mvc_guide/) · [AJAX](./docs/The_ajax_guide/) · [jQuery](./docs/The_jQuery_guide/) · [CSS Selectors](./docs/The_css_guide/)
     * **Mobile & Game Development:** [React Native](./docs/The_react_guide/) · [Android](./docs/The_android_guide/) · [iOS](./docs/The_ios_guide/) · [Unity](./docs/The_unity_guide/)

3. **Peer-Reviewed Research & International Publications (8 Papers):**
   * **[Research & Technical Publications Summary](./docs/main_research_summary/Research_summary_1.md)** — Detailed engineering case studies (Problem, proposed solution, key benefits, technical approach), several main results, performance plots, and official DOI links for all **8 international peer-reviewed papers** (PLOS One, MDPI, IEEE, and Springer).

---

## Local Preview (Docusaurus)

This website is built using [Docusaurus](https://docusaurus.io/), a modern static website generator. To preview this documentation portal locally on your machine, please follow the sections below:

## Installation

Open a command prompt window (cmd) and type:

```bash
cd <Your project directory>
npm install
```

Replace `<Your project directory>` with the directory you are working in. These commands will install the Node.js packages in that directory. 

**Note**: Also, feel free to use the package manager (`npm`, `Yarn`, `pnpm`, or `Bun`) of your choice.

## Local Development

```bash
npm run start
```

This starts a local development server at `http://localhost:3000` with live hot-reloading as `.md` / `.mdx` files in `./docs/` are edited.

## Build

```bash
npm run build
```

This command generates static content into the `build` directory, which can be served using any static content hosting service.

## Deployment

Using SSH:

```bash
USE_SSH=true npm run deploy
```

Not using SSH:

```bash
GIT_USER=<Your GitHub username> npm run deploy
```

If you are using GitHub Pages for hosting, this command is a convenient way to build the website and push to the `gh-pages` branch.
