# Google Search Console MCP Server

**Free hosted Google Search Console MCP connector for Claude, ChatGPT, Grok Build (formerly Cursor), VS Code, Codex and any MCP client, plus the open-source Python server behind it.** Ask about clicks, queries, indexing and Google AI Overviews traffic in plain language, and run a free check of how often ChatGPT mentions your site.

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE) [![Free hosted connector](https://img.shields.io/badge/Hosted_connector-Free-22c55e)](https://saveyourclicks.com/mcp/google-search-console/) [![Free AI visibility check](https://img.shields.io/badge/AI_visibility_check-Free-8b5cf6)](#free-ai-visibility-check-hosted-connector) [![MCP: Streamable HTTP + OAuth 2.1](https://img.shields.io/badge/MCP-Streamable_HTTP_%2B_OAuth_2.1-3b82f6)](https://modelcontextprotocol.io/) [![yusofansari/google-search-console-mcp MCP server](https://glama.ai/mcp/servers/yusofansari/google-search-console-mcp/badges/score.svg)](https://glama.ai/mcp/servers/yusofansari/google-search-console-mcp)

| Connector | One-click install |
|---|---|
| **Read-only** (`/mcp/gsc`, 45 tools) | [![Add to Claude](https://img.shields.io/badge/Claude-Add_connector-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=SaveYourClicks%20Search%20Console&connectorUrl=https%3A%2F%2Fsaveyourclicks.com%2Fmcp%2Fgsc%3Fvia%3Dgithub) [![Add to Cursor](https://cursor.com/deeplink/mcp-install-dark.svg)](https://cursor.com/install-mcp?name=saveyourclicks-gsc&config=eyJ1cmwiOiJodHRwczovL3NhdmV5b3VyY2xpY2tzLmNvbS9tY3AvZ3NjP3ZpYT1naXRodWIifQ%3D%3D) [![Install in VS Code](https://img.shields.io/badge/VS_Code-Install_Server-0098FF?style=for-the-badge)](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522saveyourclicks-gsc%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fsaveyourclicks.com%252Fmcp%252Fgsc%253Fvia%253Dgithub%2522%257D) [![Install in VS Code Insiders](https://img.shields.io/badge/VS_Code_Insiders-Install_Server-24bfa5?style=for-the-badge)](https://vscode.dev/redirect?url=vscode-insiders%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522saveyourclicks-gsc%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fsaveyourclicks.com%252Fmcp%252Fgsc%253Fvia%253Dgithub%2522%257D) |
| **Full access** (`/mcp/gsc-full`, 47 tools) | [![Add to Claude](https://img.shields.io/badge/Claude-Add_connector-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=SaveYourClicks%20Search%20Console%20%28full%29&connectorUrl=https%3A%2F%2Fsaveyourclicks.com%2Fmcp%2Fgsc-full%3Fvia%3Dgithub) [![Add to Cursor](https://cursor.com/deeplink/mcp-install-dark.svg)](https://cursor.com/install-mcp?name=saveyourclicks-gsc-full&config=eyJ1cmwiOiJodHRwczovL3NhdmV5b3VyY2xpY2tzLmNvbS9tY3AvZ3NjLWZ1bGw/dmlhPWdpdGh1YiJ9) [![Install in VS Code](https://img.shields.io/badge/VS_Code-Install_Server-0098FF?style=for-the-badge)](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522saveyourclicks-gsc-full%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fsaveyourclicks.com%252Fmcp%252Fgsc-full%253Fvia%253Dgithub%2522%257D) [![Install in VS Code Insiders](https://img.shields.io/badge/VS_Code_Insiders-Install_Server-24bfa5?style=for-the-badge)](https://vscode.dev/redirect?url=vscode-insiders%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522saveyourclicks-gsc-full%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fsaveyourclicks.com%252Fmcp%252Fgsc-full%253Fvia%253Dgithub%2522%257D) |

Ask *"which queries lost clicks last month?"*, *"how much traffic do I get from AI Overviews?"* or *"which of my top pages are not indexed?"* and get answers straight from your own Search Console data. No dashboards, no CSV exports, no API keys.

## Contents

- [Why this server](#why-this-server)
- [Use it in 30 seconds (hosted, free)](#use-it-in-30-seconds-hosted-free)
- [Free AI visibility check (hosted connector)](#free-ai-visibility-check-hosted-connector)
- [What you can ask](#what-you-can-ask)
- [Tools](#tools)
- [Write tools and safety (full access)](#write-tools-and-safety-full-access)
- [Privacy and security](#privacy-and-security)
- [Hosted or self-hosted?](#hosted-or-self-hosted)
- [Self-host quick start](#self-host-quick-start)
- [Run locally over stdio (Docker or Python)](#run-locally-over-stdio-docker-or-python)
- [Glama](#glama)
- [FAQ](#faq)
- [Related servers](#related-servers)

## Why this server

- **Free hosted connector, nothing to install.** Paste a URL into your AI client and sign in with Google. No API key, no Google Cloud project, no local Python.
- **Works with any MCP client** that supports remote servers: Claude (web, Desktop, mobile, Claude Code), ChatGPT, Grok Build (formerly Cursor), VS Code with GitHub Copilot, Codex, Grok, Devin, Kilo Code, Cline, Zed and more.
- **Two connectors.** Read-only for analysis (`webmasters.readonly`), or full access (`webmasters`) to also submit and remove sitemaps and add or remove properties from chat, each change confirmed by you first.
- **Google AI Overviews and AI Mode data.** Clicks, impressions and CTR from Google's AI features by page, date, country or device, next to all of Search.
- **Free AI visibility check** (hosted only): how often ChatGPT mentions and cites your site when it answers real buyer questions.
- **SEO workflows built in:** keyword cannibalization, low-hanging fruit, new and lost queries, CTR by position, indexing audits, period comparisons of up to 100,000 rows per period.
- **Your own data, your own account.** Each user signs in with their own Google account (OAuth 2.1). Search Console data is streamed to your AI client and not stored.
- **Open source (MIT).** The code in this repository is the same code that runs the hosted connectors, minus a few hosted-only extras.

## Use it in 30 seconds (hosted, free)

Pick a connector and paste its URL into your AI client:

| Connector | URL | Google scope | Tools (hosted) |
|---|---|---|---|
| Search Console, **read-only** | `https://saveyourclicks.com/mcp/gsc?via=github` | `webmasters.readonly` | 45 (all read) |
| Search Console, **full access** | `https://saveyourclicks.com/mcp/gsc-full?via=github` | `webmasters` | 47 (43 read, 4 write) |

Start with read-only if you only want reports. Choose full access if you also want to submit or remove sitemaps and add or remove properties from chat. You can add both.

Both use Streamable HTTP and OAuth 2.1 with dynamic client registration, so every client below only needs the URL; the first connection opens Google sign-in. The examples use the read-only URL and the server name `saveyourclicks-gsc`. For full access, use `https://saveyourclicks.com/mcp/gsc-full?via=github` and `saveyourclicks-gsc-full`.

### Claude (claude.ai, Claude Desktop, Claude mobile)

One click: use the **Add to Claude** button above. It opens Claude's "Add custom connector" dialog with the name and URL filled in; you review it and click **Add**.

Or by hand:

1. Open **Customize → Connectors** ([claude.ai/customize/connectors](https://claude.ai/customize/connectors)). Claude Desktop has the same screen.
2. Click **+ Add** → **Add custom connector**.
3. Paste `https://saveyourclicks.com/mcp/gsc?via=github` and click **Add**, then **Connect** and sign in with Google.
4. In a chat, turn it on under **+** → **Connectors**.

Connectors are saved to your Claude account, so they also show up in Claude Desktop, the mobile apps and Claude Code. The Free plan allows one custom connector. On Team and Enterprise plans, an Owner adds the connector under **Organization settings → Connectors**, then members click **Connect**.

### Grok Build (formerly Cursor)

One click: use the **Add to Cursor** button above (the install link still uses the Cursor name). Or add it to `~/.cursor/mcp.json` (all projects) or `.cursor/mcp.json` (one project):

```json
{
  "mcpServers": {
    "saveyourclicks-gsc": {
      "url": "https://saveyourclicks.com/mcp/gsc?via=github"
    }
  }
}
```

Save the file; the server appears under **Customize → MCPs** and asks you to sign in on first use. In the Grok Build terminal app:

```bash
grok mcp add --transport http saveyourclicks-gsc https://saveyourclicks.com/mcp/gsc?via=github
```

### ChatGPT

1. Open **Plugins** ([chatgpt.com/plugins](https://chatgpt.com/plugins)) → **+** → **Add custom MCP server**.
2. Enter a name (for example "SaveYourClicks Search Console") and the server URL `https://saveyourclicks.com/mcp/gsc?via=github`.
3. Authentication: **OAuth**, and leave the client credentials empty.
4. Tick **I understand and want to continue**, then **Create as a plugin**, install it and sign in with Google.
5. In a chat, type `@` and pick it.

Plans: OpenAI documents custom MCP servers on ChatGPT web for **Business** (admins and owners) and **Enterprise/Edu** (with the "Create plugins with MCPs" permission). Pro users report it works after turning on **Developer mode** in Settings → Security; Plus is not confirmed. On Free, Go or Plus, use the Codex route below, which works on every ChatGPT plan.

### VS Code (GitHub Copilot)

One click: use the **Install in VS Code** or **VS Code Insiders** button above. Or run **MCP: Add Server** → **HTTP** → paste the URL, or add it to `.vscode/mcp.json` (note the `servers` key):

```json
{
  "servers": {
    "saveyourclicks-gsc": {
      "type": "http",
      "url": "https://saveyourclicks.com/mcp/gsc?via=github"
    }
  }
}
```

From a terminal:

```bash
code --add-mcp '{"name":"saveyourclicks-gsc","type":"http","url":"https://saveyourclicks.com/mcp/gsc?via=github"}'
```

MCP works on Copilot Free, Pro, Pro+ and Max. On Copilot Business and Enterprise, an admin must turn on the "MCP servers in Copilot" policy (off by default).

### Claude Code

```bash
claude mcp add --transport http --scope user saveyourclicks-gsc https://saveyourclicks.com/mcp/gsc?via=github
```

Then start `claude`, run `/mcp`, pick the server and sign in with Google. If you already added the connector on claude.ai with the same account, it is there already. Claude Code needs a paid Claude plan or a Console (API) account.

### Codex (CLI, IDE extension, ChatGPT desktop app)

```bash
codex mcp add saveyourclicks-gsc --url https://saveyourclicks.com/mcp/gsc?via=github
codex mcp login saveyourclicks-gsc
```

Or in `~/.codex/config.toml`:

```toml
[mcp_servers.saveyourclicks-gsc]
url = "https://saveyourclicks.com/mcp/gsc?via=github"
```

The Codex CLI, the Codex IDE extension and the ChatGPT desktop app share this config. In the desktop app you can also use **Settings → MCP servers → Add server** (Streamable HTTP). Codex is included in every ChatGPT plan, Free and Go too.

<details>
<summary><strong>More clients</strong>: Grok, Devin, Kilo Code, Cline, Antigravity, Gemini CLI, Zed, goose, LM Studio, Raycast, Perplexity, Copilot Studio</summary>

Any client that supports remote MCP servers over Streamable HTTP with OAuth works the same way: paste the URL and sign in with Google.

- **Grok (grok.com):** [grok.com/connectors](https://grok.com/connectors) → **New Connector** → **Custom** → paste the URL → sign in. On Grok Business and Enterprise, an admin adds the connector first in console.x.ai.
- **Devin Desktop (formerly Windsurf):** `~/.config/devin/mcp_config.json` or `.devin/mcp_config.json`:
  ```json
  { "mcpServers": { "saveyourclicks-gsc": { "url": "https://saveyourclicks.com/mcp/gsc?via=github", "transport": "http" } } }
  ```
- **Devin CLI:** `devin mcp add -s user saveyourclicks-gsc https://saveyourclicks.com/mcp/gsc?via=github`, then `devin mcp login saveyourclicks-gsc`.
- **Devin (app.devin.ai):** **Customize → MCPs** → **+** → **New MCP** → transport **HTTP** → URL → Authentication **Automatic** → **Add** → **Connect**. Choose **Access: Personal** so each member signs in with their own Google account.
- **Kilo Code:** **Settings → MCP** → **Add Server** → **Remote (HTTP)**, or `kilo.jsonc`:
  ```json
  { "mcp": { "saveyourclicks-gsc": { "type": "remote", "url": "https://saveyourclicks.com/mcp/gsc?via=github", "enabled": true } } }
  ```
- **Cline:** **MCP Servers** → **Remote Servers** → name, URL, transport **Streamable HTTP**. In `cline_mcp_settings.json` set `"type": "streamableHttp"` (without it Cline assumes SSE). CLI: `cline mcp add saveyourclicks-gsc https://saveyourclicks.com/mcp/gsc?via=github --transport http --yes`, then `cline mcp` → **Authorize OAuth**.
- **Antigravity (CLI, app, IDE):** `agy mcp add --type http saveyourclicks-gsc https://saveyourclicks.com/mcp/gsc?via=github`, or `"serverUrl": "https://saveyourclicks.com/mcp/gsc?via=github"` in `mcp_config.json`, then `/mcp` → **Authenticate**.
- **Gemini CLI:** `gemini mcp add --transport http saveyourclicks-gsc https://saveyourclicks.com/mcp/gsc?via=github` (in `settings.json` use `httpUrl`, not `url`), then `/mcp auth saveyourclicks-gsc`.
- **Zed:** **Settings → AI → MCP Servers** → **Add Remote Server**, or `"context_servers": { "saveyourclicks-gsc": { "url": "https://saveyourclicks.com/mcp/gsc?via=github" } }`.
- **goose:** **Extensions** → **Add custom extension** → type **Streamable HTTP** → URL.
- **LM Studio (0.3.17+):** [one-click install link](https://lmstudio.ai/install-mcp?name=saveyourclicks-gsc&config=eyJ1cmwiOiJodHRwczovL3NhdmV5b3VyY2xpY2tzLmNvbS9tY3AvZ3NjP3ZpYT1naXRodWIifQ%3D%3D), or `"url"` in `~/.lmstudio/mcp.json`. Tool use depends on the local model you load.
- **Raycast (Pro):** **Install MCP Server** → transport **HTTP** → URL → OAuth type **Dynamic** → **Sign In**.
- **Perplexity (Pro, Enterprise):** **Account settings → Connectors** → **+ Custom connector** → **Remote** → URL; under **Advanced** choose OAuth and Streamable HTTP.
- **Microsoft Copilot Studio:** agent → **Tools** → **Add a tool** → **New tool** → **Model Context Protocol** → URL → **OAuth 2.0**, type **Dynamic discovery**.

</details>

## Free AI visibility check (hosted connector)

> **Ask: "Check my AI visibility for example.com"**

Both hosted Search Console connectors include `check_ai_visibility`, a free check of how visible your site is in ChatGPT. It asks ChatGPT (with web search) about **20 real buyer questions** from your market and reports:

- **Mention rate:** in how many of the answers your brand is named.
- **Average position** of your brand when it is mentioned.
- **Citations:** how often your site is cited as a source.
- **Competitors** ChatGPT names instead of you.
- **Sources** ChatGPT relies on for your market.
- Where available, questions where competitors were named and you were not, and suggested next steps.

How it works:

- Just ask your assistant. Brand, country and language are optional (for example `brand: Example`, `country: US`, `language: en`); `.ir` domains are checked for the Iranian market in Persian automatically.
- A run takes **3 to 7 minutes**. The assistant starts it and fetches the result a few minutes later with the returned `check_id`; if it says "still running", ask again shortly.
- A finished result for a domain is **reused for 7 days**.
- **Only the domain** (plus the optional brand, country and language) is sent to the checker. No Search Console data leaves your connection.
- The result links to the **full report, free, in Outbloom**.
- In the Search Console connectors, when a period comparison shows impressions holding steady while CTR falls, the assistant may mention the check (at most once a week per connection). The connector tells the assistant to run it only when you ask.

The free check measures ChatGPT only. To track every AI engine over time (ChatGPT, Gemini, Google AI Overviews, AI Mode, Claude, Perplexity and more), see [Outbloom AI visibility](https://outbloom.ai/ai-visibility).

`check_ai_visibility` is part of the hosted connectors only (powered by Outbloom). It is not included in the open-source code in this repository.

## What you can ask

- "Which queries lost the most clicks on example.com in the last 28 days compared with the 28 days before?"
- "Find keyword cannibalization: queries where two or more of my pages compete."
- "Show my low-hanging fruit: queries on positions 4 to 20 with lots of impressions."
- "How many clicks and impressions did example.com get from Google AI Overviews and AI Mode last month, by page?"
- "Which of my 20 most visible pages are not indexed, and why?"
- "Inspect https://example.com/pricing/ and tell me when Google last crawled it."
- "Compare CTR on mobile and desktop by country for the last 3 months."
- "Which new queries appeared this month that we never ranked for before?"
- "Give me an SEO performance report for the last 28 days."
- "Which pages get traffic from Google Discover?"
- "Check my AI visibility for example.com." (hosted connectors)
- "Submit https://example.com/sitemap.xml to Search Console." (full access: you see a preview and confirm first)

## Tools

The full-access connector has every tool below. The read-only connector has the same read tools; there, `submit_sitemap` and `delete_sitemap` change nothing and answer with a direct link to the property's Sitemaps report, and `add_site` / `delete_site` are not available.

Every tool carries a human title and MCP annotations (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`), so clients such as Claude and ChatGPT can tell read tools from write tools and ask you before a write.

**Core / generic**

| Tool | Title | What it does | Access |
|---|---|---|---|
| `search_analytics` | Search Analytics Query | Custom query: up to 3 dimensions (query, page, country, device, date, search appearance), filters, search type (web, image, video, news, Discover, Google News), fresh or final data, and `scope="generativeAi"` for AI features data | read |
| `get_ai_features_performance` | Get AI Features Performance | Clicks, impressions and CTR inside Google AI Overviews and AI Mode by page, date, country or device (data from 2026-05-18), optionally next to all of Search with the AI share | read |
| `search_analytics_comparison` | Compare Search Analytics Periods | Two date ranges side by side for any dimensions, with changes; pages through up to 100,000 rows per period and sorts by any value or change | read |

**Performance overview**

| Tool | Title | What it does | Access |
|---|---|---|---|
| `get_performance_overview` | Get Performance Overview | Daily clicks, impressions, CTR and average position | read |
| `get_performance_summary` | Get Performance Summary | Totals for a period: clicks, impressions, average CTR and position | read |

**Queries**

| Tool | Title | What it does | Access |
|---|---|---|---|
| `get_top_queries` | Get Top Queries | Top search queries by clicks | read |
| `get_queries_for_page` | Get Queries for Page | All queries that bring traffic to one page | read |
| `get_query_trend` | Get Query Trend | Daily trend of one query | read |
| `get_branded_queries` | Get Branded vs Non-Branded Queries | Branded and non-branded queries side by side, from brand terms you give | read |
| `get_query_opportunities` | Get Query Opportunities | Queries with many impressions but a low CTR | read |
| `get_low_hanging_fruit` | Get Low-Hanging Fruit Queries | Queries on positions 4 to 20 with enough impressions to move up | read |
| `get_long_tail_queries` | Get Long-Tail Queries | Queries of 4 or more words | read |

**Pages**

| Tool | Title | What it does | Access |
|---|---|---|---|
| `get_top_pages` | Get Top Pages | Top pages by clicks | read |
| `get_pages_for_query` | Get Pages for Query | All pages that rank for one query (cannibalization check) | read |
| `get_page_performance` | Get Page Performance | Daily trend of one page | read |
| `get_page_query_coverage` | Get Page Query Coverage | Pages ranked by how many different queries they appear for | read |

**Country, device and search appearance**

| Tool | Title | What it does | Access |
|---|---|---|---|
| `get_performance_by_country` | Get Performance by Country | Performance by country | read |
| `get_performance_by_device` | Get Performance by Device | Performance on desktop, mobile and tablet | read |
| `get_performance_by_search_appearance` | Get Performance by Search Appearance | Performance by search appearance type (rich results and other features) | read |
| `get_country_device_matrix` | Get Country and Device Matrix | Every country and device combination | read |

**Search type specific**

| Tool | Title | What it does | Access |
|---|---|---|---|
| `get_discover_performance` | Get Discover Performance | Google Discover performance by page | read |
| `get_discover_trend` | Get Discover Trend | Daily Google Discover trend | read |
| `get_google_news_performance` | Get Google News Performance | Google News performance by page | read |
| `get_image_search_performance` | Get Image Search Performance | Image search performance by query | read |
| `get_video_search_performance` | Get Video Search Performance | Video search performance by query | read |

**Advanced analysis**

| Tool | Title | What it does | Access |
|---|---|---|---|
| `get_query_page_matrix` | Get Query and Page Matrix | Query and page pairs, for finding keyword cannibalization | read |
| `get_position_distribution` | Get Position Distribution | How many queries rank in each position bucket | read |
| `get_ctr_by_position` | Get CTR by Position | Your actual CTR at each position against expected rates | read |
| `get_top_growing_queries` | Get Top Growing Queries | Queries that grew the most against the previous period | read |
| `get_top_declining_queries` | Get Top Declining Queries | Queries that dropped the most against the previous period | read |
| `get_new_queries` | Get New Queries | Queries that appeared in this period and not in the previous one | read |
| `get_lost_queries` | Get Lost Queries | Queries that were there in the previous period and are gone now | read |

**URL inspection**

| Tool | Title | What it does | Access |
|---|---|---|---|
| `inspect_url` | Inspect URL | Index status, last crawl, canonical and mobile usability of one URL | read |
| `batch_inspect_urls` | Batch Inspect URLs | Index status of a list of URLs (about 50 per batch) | read |

**Sitemaps**

| Tool | Title | What it does | Access |
|---|---|---|---|
| `list_sitemaps` | List Sitemaps | Sitemaps submitted for the property | read |
| `get_sitemap` | Get Sitemap | Details of one sitemap | read |

**Sites**

| Tool | Title | What it does | Access |
|---|---|---|---|
| `list_sites` | List Sites | Search Console properties your Google account can access, with your permission level | read |
| `get_site` | Get Site | Details and permission level of one property | read |

**SEO analysis workflows**

| Tool | Title | What it does | Access |
|---|---|---|---|
| `content_opportunities` | Find Content Opportunities | Pages with many impressions but a low CTR on positions 5 to 20, scored by potential gain | read |
| `seo_performance_report` | SEO Performance Report | Current against previous period: totals, changes, top queries and pages, growing and declining queries | read |
| `indexing_audit` | Indexing Audit | Inspects your most visible pages and groups them by index verdict | read |

**Write tools** (full-access connector only, two-step confirm)

| Tool | Title | What it does | Access |
|---|---|---|---|
| `submit_sitemap` | Submit Sitemap | Submit or resubmit a sitemap inside the property so Google reads it again | write |
| `delete_sitemap` | Delete Sitemap | Remove a submitted sitemap (pages already indexed stay in Google) | write |
| `add_site` | Add Site | Add a property (`sc-domain:example.com` or a URL prefix); you then verify ownership in Search Console | write |
| `delete_site` | Delete Site | Remove a property from your Search Console list | write |

On the read-only connector, `submit_sitemap` (title "Submit Sitemap (Search Console Link)") and `delete_sitemap` ("Delete Sitemap (Search Console Link)") are read tools: they change nothing and return a direct link to the property's Sitemaps report.

**Hosted extras** (hosted connectors only, not in this repository)

| Tool | Title | What it does | Access |
|---|---|---|---|
| `check_ai_visibility` | Check AI Visibility (ChatGPT) | The [free AI visibility check](#free-ai-visibility-check-hosted-connector): mention rate, position, citations, competitors and sources in ChatGPT answers | read |
| `get_professional_help` | Get Professional Help | Contact options for hands-on SEO help; used only when you ask for it | read |

**Counts:** hosted read-only 45 (41 data tools, 2 sitemap link tools, 2 extras); hosted full access 47 (43 read, 4 write). This repository: read-only server 43, full-access server 45 (41 read, 4 write).

## Write tools and safety (full access)

The four write tools on `/mcp/gsc-full` never change anything in one call:

1. **Preview.** The first call changes nothing. It returns a plain-language preview and a one-time confirm token, valid for 10 minutes and tied to your connection and those exact arguments.
2. **Confirm.** Only after you say yes does the assistant call again with the token. The server checks the current state again and refuses if it changed since the preview.

Guards on top of that:

- At most 25 changes per connection per day.
- You need owner or full-user rights on the property.
- A sitemap must be inside the property. The preview also fetches it and warns if it does not answer or does not look like a sitemap.
- Every preview and every change is logged with the values before and after and the result, so it can be checked and undone.
- The write tools are annotated as destructive, so clients such as Claude also ask for your permission before running them.

## Privacy and security

- **Your Search Console data is not stored.** It is fetched live with your own Google token and streamed to your AI client.
- **What is kept:** OAuth tokens (MCP access token 24 hours, refresh token 90 days), your Google account email, a log of which tools were called with their arguments (never the data Google returns), and for write tools a record of each change.
- **Per-user isolation:** each user signs in with their own Google account and sees only the properties that account can access.
- **Least privilege:** read-only uses `webmasters.readonly`; only the full-access connector asks for `webmasters`.
- **Disconnect any time** at [Google Account permissions](https://myaccount.google.com/permissions), and remove the connector from your AI client.
- **The AI visibility check** sends only the domain and the optional brand, country and language to the checker, never Search Console data.
- HTTPS only. The hosted service follows the [Google API Services User Data Policy](https://developers.google.com/terms/api-services-user-data-policy). Full details: [saveyourclicks.com/privacy](https://saveyourclicks.com/privacy/).

## Hosted or self-hosted?

| | Hosted connector (free) | Self-hosted (this repository) |
|---|---|---|
| Setup | Paste a URL, sign in with Google | Your own Google Cloud project, OAuth client and HTTPS server |
| Cost | Free | Free (MIT); you pay for your own hosting |
| Read-only connector | 45 tools | 43 tools |
| Full-access connector | 47 tools (43 read, 4 write) | 45 tools (41 read, 4 write) |
| Free AI visibility check (`check_ai_visibility`) | Yes | No |
| `get_professional_help` | Yes | No |
| AI features data, URL inspection, SEO workflows | Yes | Yes |
| Two-step writes, limits, change log | Yes | Yes |
| Google OAuth app | Run by SaveYourClicks | Your own |
| Updates | Automatic | `git pull` |

Also left out of the open-source copy: the optional opt-in emails, the "Connected" page after sign-in (the server sends you straight back to your AI client instead), and a one-time reconnect notice. They load only when their files exist (`shared/optional.py`), so the core server runs without them.

## Self-host quick start

You need Python 3.10 or newer (tested on 3.12), a Google Cloud project and a public HTTPS host for remote clients such as claude.ai.

```bash
git clone https://github.com/yusofansari/google-search-console-mcp.git
cd google-search-console-mcp
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # then fill it in (see below)
python gsc/run.py           # read-only server:   127.0.0.1:8101, endpoint /mcp/gsc
python gsc_full/run.py      # full-access server: 127.0.0.1:8103, endpoint /mcp/gsc-full
```

`requirements.txt` pins `mcp[cli]>=1.27.0,<2`. Keep the pin: mcp 2.x renamed FastMCP and breaks this code.

**1. Google Cloud setup**

1. In the [Google Cloud console](https://console.cloud.google.com/), create a project and enable the **Google Search Console API**.
2. Set up the OAuth consent screen and add the scopes `webmasters.readonly` (read-only server), `webmasters` (full-access server) and `userinfo.email`. The Search Console scopes are not sensitive scopes, so no Google data-access review is needed for them. While the app is in Testing, only the test users you list can sign in.
3. Create an OAuth client ID of type **Web application** with these authorized redirect URIs:
   - `<MCP_BASE_URL>/mcp/gsc/callback`
   - `<MCP_BASE_URL>/mcp/gsc-full/callback` (if the full-access server uses the same client)

**2. Environment** (`.env`, every variable is documented in [`.env.example`](.env.example))

| Variable | Required | Meaning |
|---|---|---|
| `GOOGLE_CLIENT_ID` / `GOOGLE_CLIENT_SECRET` | yes | The OAuth client from step 1 |
| `MCP_BASE_URL` | yes | Public base URL, no trailing slash (for example `https://mcp.example.com`). The OAuth issuer, the endpoints `<base>/mcp/gsc` and `<base>/mcp/gsc-full` and the Google redirect URIs are built from it |
| `GSCFULL_GOOGLE_CLIENT_ID` / `GSCFULL_GOOGLE_CLIENT_SECRET` | no | A separate OAuth client for the full-access server; empty = the main client |
| `MCP_BRAND_NAME` | no | Your name in a few tool texts and in the sitemap check's User-Agent |

Fixed in code: ports 8101 (read-only) and 8103 (full access) on 127.0.0.1, SQLite database in `data/mcp.db`, MCP access token 24 hours, refresh token 90 days, stateless Streamable HTTP with JSON responses, OAuth 2.1 with dynamic client registration and PKCE.

**3. Run it behind HTTPS**

[`deploy/`](deploy/) has systemd units (`mcp-gsc-public.service`, `mcp-gscfull-public.service`) and nginx location blocks (`nginx-gsc-public.conf`, `nginx-gsc-full-public.conf`) for the MCP endpoint, the OAuth routes and the two `.well-known` metadata paths. Then add `<MCP_BASE_URL>/mcp/gsc` to your AI client like the hosted URL above.

**4. Check it**

```bash
curl https://mcp.example.com/mcp/gsc            # health check: "ok"
python tests/test_annotations.py --env .env     # titles and read/write annotations of every tool
```

**Layout**

```
gsc/          read-only server: tools (server.py), HTTP entry point (run.py) and stdio entry point (stdio.py)
gsc_full/     full-access server (run.py) and the guarded write tools (writes.py)
shared/       OAuth 2.1 provider, Google callback, SQLite token store, annotations, tool-call log, config
deploy/       systemd and nginx examples
tests/        annotation checks
```

**How it works:** the server is built on FastMCP (MCP Python SDK). It acts as an OAuth 2.1 authorization server for your AI client (dynamic client registration, PKCE) and hands the user on to Google's consent screen. Google tokens stay on the server; the client only gets its own MCP token. Each tool call uses the signed-in user's Google token to query the Search Console API and returns the result directly.

## Run locally over stdio (Docker or Python)

For MCP clients that start a local process instead of connecting to a URL. This mode has no OAuth server and no web host: it uses one Google account, given as a refresh token. Without any Google settings the server still starts and lists its 43 tools, so you can inspect it first.

```bash
docker build -t gsc-mcp .
docker run -i --rm \
  -e GOOGLE_CLIENT_ID=... -e GOOGLE_CLIENT_SECRET=... -e GOOGLE_REFRESH_TOKEN=... \
  gsc-mcp

# or without Docker, after pip install -r requirements.txt
python gsc/stdio.py
```

| Variable | Required | Meaning |
|---|---|---|
| `GOOGLE_CLIENT_ID` / `GOOGLE_CLIENT_SECRET` | to call tools | An OAuth client of your own (Google Cloud project with the Google Search Console API enabled) |
| `GOOGLE_REFRESH_TOKEN` | to call tools | A refresh token of that client with the scope `https://www.googleapis.com/auth/webmasters.readonly`. One way to get it: add `https://developers.google.com/oauthplayground` as a redirect URI of the client, then use the [OAuth 2.0 Playground](https://developers.google.com/oauthplayground) with "Use your own OAuth credentials" |

Client configuration (Claude Desktop, Cursor and others use the same shape):

```json
{
  "mcpServers": {
    "gsc-mcp": {
      "command": "docker",
      "args": ["run", "-i", "--rm", "-e", "GOOGLE_CLIENT_ID", "-e", "GOOGLE_CLIENT_SECRET", "-e", "GOOGLE_REFRESH_TOKEN", "gsc-mcp"],
      "env": { "GOOGLE_CLIENT_ID": "...", "GOOGLE_CLIENT_SECRET": "...", "GOOGLE_REFRESH_TOKEN": "..." }
    }
  }
}
```

## Glama

[![yusofansari/google-search-console-mcp MCP server](https://glama.ai/mcp/servers/yusofansari/google-search-console-mcp/badges/score.svg)](https://glama.ai/mcp/servers/yusofansari/google-search-console-mcp)

This server is listed on [Glama](https://glama.ai/mcp/servers/yusofansari/google-search-console-mcp). The listing lets you browse its tools, check its quality score and try it in the browser with the [MCP Inspector](https://glama.ai/mcp/inspector) before you install anything. The free hosted version is listed there as well: [SaveYourClicks Google Search Console](https://glama.ai/mcp/connectors/com.saveyourclicks/google-search-console) and [SaveYourClicks Google Search Console (full access)](https://glama.ai/mcp/connectors/com.saveyourclicks/google-search-console-full).

## FAQ

**Is it really free?**
Yes. The hosted connectors and the AI visibility check cost nothing, and the code is MIT-licensed. Your AI client may limit custom connectors by plan (for example one custom connector on the Claude Free plan).

**Read-only or full access: which should I add?**
Read-only covers every report, URL inspection and the AI features data. Add full access only if you want to submit or remove sitemaps and add or remove properties from chat. Every write needs your yes after a preview.

**Does Google show an "unverified app" screen?**
Not for the Search Console connectors: their scopes are not sensitive. The Google Analytics and Google Ads connectors show Google's unverified-app screen until Google's review of those scopes is finished; there, choose **Advanced**, then continue to SaveYourClicks.

**Is my data stored?**
No Search Console data is stored. Only OAuth tokens, your account email, a log of tool names and arguments, and change records for write tools are kept. See [Privacy and security](#privacy-and-security).

**Which AI clients work?**
Any client that supports remote MCP servers over Streamable HTTP with OAuth: Claude, ChatGPT, Grok Build (formerly Cursor), VS Code, Claude Code, Codex, Grok, Devin, Kilo Code, Cline and the others listed above.

**Where does the AI Overviews data come from?**
From Google's own Search Console API (`scope="generativeAi"`). Google reports it from 2026-05-18, by page, date, country or device, but not by query, and without a position.

**Is the AI visibility check in the open-source code?**
No. It runs on the hosted connectors only, because it calls Outbloom's API with a private key. It measures ChatGPT; for other AI engines and ongoing tracking, see [Outbloom](https://outbloom.ai/ai-visibility).

**How do I disconnect?**
Remove the connector in your AI client and revoke access at [Google Account permissions](https://myaccount.google.com/permissions).

## Links

- Google Search Console MCP connector page: [saveyourclicks.com/mcp/google-search-console](https://saveyourclicks.com/mcp/google-search-console/) (also in [Persian](https://saveyourclicks.com/mcp/google-search-console/fa/) and [Arabic](https://saveyourclicks.com/mcp/google-search-console/ar/))
- All SaveYourClicks MCP connectors: [saveyourclicks.com/mcp](https://saveyourclicks.com/mcp/)
- Privacy policy: [saveyourclicks.com/privacy](https://saveyourclicks.com/privacy/)

## Related servers

- [**google-analytics-mcp**](https://github.com/yusofansari/google-analytics-mcp): Google Analytics 4 MCP server. Hosted connector `https://saveyourclicks.com/mcp/ga4?via=github` (46 tools, read-only).
- [**google-ads-mcp**](https://github.com/yusofansari/google-ads-mcp): Google Ads MCP server with guarded writes and manager (MCC) accounts. Hosted connector `https://saveyourclicks.com/mcp/gads?via=github` (62 tools).

## License

[MIT](LICENSE)

## Author

**Yusof Ansari-Renani** — [saveyourclicks.com](https://saveyourclicks.com)

- [LinkedIn](https://www.linkedin.com/in/yusof-ansari-renani-325319222/)
- [Telegram](https://t.me/yusofansari)

---

*Keywords: Google Search Console MCP, GSC MCP server, Search Console MCP connector, remote MCP server, Claude connector, ChatGPT MCP, Grok Build MCP, Cursor MCP, VS Code MCP, Codex MCP, Model Context Protocol, Google AI Overviews data, AI Mode, AI visibility check, generative engine optimization, SEO automation, Search Console API.*
