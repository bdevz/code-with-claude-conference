#!/usr/bin/env python3
"""
Generate beautiful HTML summary pages for Code with Claude SF 2026 conference.

Follows Thariq's "Unreasonable Effectiveness of HTML" approach:
- Rich visual design with CSS custom properties
- SVG diagrams and illustrations
- Interactive navigation (tabs, collapsible sections)
- Mobile responsive
- Single self-contained HTML files

Usage:
    python generate_html.py                    # Generate from recap data
    python generate_html.py --from-transcripts # Also include transcript data if available
"""

import argparse
import html
import json
import math
from pathlib import Path
from textwrap import dedent

BASE_DIR = Path(__file__).parent.parent
HTML_DIR = BASE_DIR / "html-summaries"
TRANSCRIPT_DIR = BASE_DIR / "transcripts"

# ─── Conference content synthesized from multiple sources ────────────────────
# Sources: simonwillison.net, blakecrosley.com, claude.com session pages,
#          Whisper transcripts (actual content verified against recordings)

CONFERENCE_DATA = {
    "event": {
        "name": "Code with Claude 2026",
        "location": "San Francisco",
        "date": "May 6, 2026",
        "tagline": "Hands-on workshops, live demos, and conversations with the teams behind Claude",
    },
    "major_announcements": [
        "API volume increased 17x year-on-year",
        "Claude Code 5-hour rate limits doubled across Pro, Max, Team, and Enterprise",
        "Peak-hours throttling removed for Pro and Max tiers",
        "SpaceX Colossus partnership: 300+ MW, 220,000+ NVIDIA GPUs",
        "Claude Design launched through Anthropic Labs",
        "Vercept acquisition for computer-use capabilities",
        "Microsoft 365 integration (Excel, PowerPoint, Word)",
        "10 financial-services agent templates",
        "8 new data connector partners",
        "Claude Managed Agents: Dreaming, Outcomes, Multi-agent Orchestration",
    ],
    "sessions": [
        {
            "id": "01-opening-keynote",
            "title": "Opening Keynote",
            "speakers": [
                {"name": "Ami Vora", "role": "Chief Product Officer"},
                {"name": "Dianne Penn", "role": "Head of Product for Research"},
                {"name": "Angela Jiang", "role": "Product"},
                {"name": "Katelyn Lesse", "role": "Product"},
                {"name": "Cat Wu", "role": "Head of Product, Claude Code"},
                {"name": "Boris Cherny", "role": "Head of Claude Code"},
            ],
            "video_id": "GMIWm5y90xA",
            "duration": "~45 min",
            "key_points": [
                "API volume increased 17x year-on-year on Anthropic's platform",
                "Doubled Claude Code five-hour rate limits for Pro, Max, Team, and Enterprise",
                "SpaceX Colossus partnership for 300+ MW compute capacity (220K+ GPUs)",
                "Developer velocity stories: Stripe integration, Binti going from idea to production in days",
                "Mythos model read entire OpenBSD source tree and found a 27-year-old vulnerability",
                "Opus 4.7 and Claude Design announced; task horizons expanding from minutes to hours",
                "Managed Agents launch: advisor strategy, multi-agent orchestration, outcomes, dreaming",
                "Eve Legal used advisor strategy for frontier quality at 5x lower cost",
                "Claude Code surfaces: CLI, IDE, Desktop App with code review, remote agents, CI auto-fix",
                "Mercado Libre (23K engineers) targeting 90% autonomous coding by Q3",
                "Routines and async development: 'the person who owns the PR never sees a red X'",
            ],
            "themes": ["Scale", "Infrastructure", "Developer Impact", "Managed Agents", "Async Development"],
            "quotes": [
                {"text": "Year over year, API volume is up nearly 17X on the Cloud platform.", "speaker": "Ami Vora"},
                {"text": "We are doubling Cloud Code's five hour rate limits for pro, max, team and seat-based enterprise plans.", "speaker": "Ami Vora"},
                {"text": "Mythos read the entire OpenBSD source tree and found a 27-year-old vulnerability.", "speaker": "Ami Vora"},
                {"text": "Models can now work for hours on end. And tomorrow, we'll have agents that are proactive, always on.", "speaker": "Dianne Penn"},
                {"text": "Design for the next version of Cloud, not just the current one.", "speaker": "Dianne Penn"},
                {"text": "Eve Legal used the advisor strategy and got frontier model quality at five times lower cost.", "speaker": "Angela Jiang"},
                {"text": "Mercado Libre targeting 90% autonomous coding by Q3.", "speaker": "Cat Wu"},
                {"text": "A lot of code is going to be written in an async way.", "speaker": "Boris Cherny"},
                {"text": "The default isn't 'I'm going to prompt Claude Code.' The default is 'I will have Claude prompt Claude Code.'", "speaker": "Boris Cherny"},
            ],
            "details": dedent("""
                The opening keynote was a sweeping tour of Anthropic's developer platform, with six
                speakers covering infrastructure scale, research advances, managed agents, Claude Code,
                and the async development future.

                Ami Vora (CPO) opened with the headline numbers: API volume up 17x year-over-year,
                with rate limits being doubled across all paid tiers and peak-hours throttling eliminated.
                She anchored the growth story with real developer impact -- Stripe's API integration
                and Binti's journey from idea to production in days, not months. The SpaceX Colossus
                partnership (300+ MW, 220,000+ NVIDIA GPUs) was announced to address growing compute
                demand. A memorable moment: the Mythos model read the entire OpenBSD source tree and
                discovered a 27-year-old security vulnerability.

                Dianne Penn presented the research trajectory, introducing Opus 4.7 and Claude Design.
                She described the exponential expansion of task horizons -- models that once handled
                minutes-long tasks can now sustain work for hours, with always-on proactive agents
                on the horizon. Her call to action: "Design for the next version of Cloud, not just
                the current one."

                Angela Jiang and Katelyn Lesse unveiled Managed Agents with three major capabilities:
                the advisor strategy (pairing frontier models with smaller executors, demonstrated by
                Eve Legal achieving 5x cost savings), multi-agent orchestration for complex workflows,
                and outcomes-based self-correction. They closed with a dreaming demo featuring "Lumara,"
                a fictional moon-landing startup whose agents autonomously reviewed and improved their
                own session histories overnight.

                Cat Wu walked through Claude Code's three surfaces (CLI, IDE, Desktop App) and highlighted
                code review, remote agents, CI auto-fix, and routines. Shopify and Mercado Libre
                (23,000 engineers targeting 90% autonomous coding by Q3) were featured as power users.

                Boris Cherny closed the keynote by demonstrating async development and routines -- the
                vision of developers waking up to PRs ready to merge. His key insight: the future
                default is not prompting Claude Code directly, but having Claude prompt Claude Code
                on your behalf, with CI AutoFix ensuring "the person who owns the PR never sees a red X."
            """).strip(),
            "transcript_highlights": [
                "Good morning everyone. It is such a pleasure to see you all.",
                "Year over year, API volume is up nearly 17X on the Cloud platform.",
                "We're doubling Cloud Code's five hour rate limits for pro, max, team and seat-based enterprise plans.",
                "What I love about this is it wasn't just fast -- Binti went from idea to production in days.",
                "Mythos read the entire OpenBSD source tree and found a 27-year-old vulnerability that had been hiding in plain sight.",
                "We announced a partnership with SpaceX for over 300 megawatts of new compute capacity.",
                "Models can now work for hours on end. And tomorrow, we'll have agents that are proactive, always on.",
                "Design for the next version of Cloud, not just the current one.",
                "Eve Legal used the advisor strategy and got frontier model quality at five times lower cost.",
                "The dreaming demo showed Lumara -- a moon-landing startup -- with agents reviewing their own sessions overnight.",
                "Three surfaces for Claude Code: CLI for maximum control, IDE for visual tracking, Desktop App for full GUI.",
                "Shopify is deploying code review across their entire engineering organization.",
                "Mercado Libre, 23,000 engineers, targeting 90% autonomous coding by Q3.",
                "A lot of code is going to be written in an async way.",
                "The person who owns the PR is never going to see a red X.",
                "The default isn't 'I'm going to prompt Claude Code.' The default is 'I will have Claude prompt Claude Code.'",
                "Routines are higher-order prompts -- you set them up and they run without your intervention.",
                "CI AutoFix means when tests fail, Claude automatically prompts Claude Code to fix the issues.",
                "We're not just making models faster. We're making the entire development workflow async.",
                "Thank you all for being here. This is just the beginning.",
            ],
        },
        {
            "id": "02-whats-new-claude-code",
            "title": "What's New in Claude Code",
            "speakers": [
                {"name": "Dickson Tsai", "role": "Engineer, Claude Code"},
            ],
            "video_id": "IMZa42k6L6M",
            "duration": "~25 min",
            "key_points": [
                "Remote Control: start a session on one machine, pick it up on your phone",
                "Flicker-free rendering with full-screen virtualized scrollback mode",
                "Voice mode added to Claude Code for hands-free interaction",
                "Cloud Code Desktop: pin sections, split view, plan view, diff view, file view, chapter/table of contents",
                "Auto Mode: permission classifier decides destructive actions and prompt injection risks",
                "Work Trees: isolated Git branches per feature with shared node_modules",
                "Auto Memory: Claude manages a memory.md directory per project automatically",
                "Code Review: multi-phase, multi-agent review pattern (/ultra-review)",
                "Routines: cron schedules, webhooks, API endpoints, /loop command for automation",
                "Tool Search: indirection layer enabling far more tools than can fit in context",
            ],
            "themes": ["Developer Experience", "Automation", "Multi-surface", "Agent Infrastructure"],
            "quotes": [
                {"text": "Auto mode is a new permissions mode where Cloud makes permission decisions on your behalf using a classifier.", "speaker": "Dickson Tsai"},
                {"text": "Work trees are my favorite feature.", "speaker": "Dickson Tsai"},
                {"text": "With auto memory, we let Cloud accumulate knowledge across sessions.", "speaker": "Dickson Tsai"},
                {"text": "Routines help you create sessions that trigger without your intervention.", "speaker": "Dickson Tsai"},
            ],
            "details": dedent("""
                Dickson Tsai delivered a feature-packed tour of everything new in Claude Code,
                organized around two themes: developer experience and agent infrastructure.

                On the developer experience side, Remote Control lets you start a Claude Code
                session on your laptop and seamlessly pick it up on your phone -- perfect for
                monitoring long-running tasks on the go. Flicker-free rendering solves the visual
                noise problem with a full-screen virtualized scrollback mode (CLAUDE_CODE_NO_FLICKER=1).
                Voice mode allows hands-free interaction with Claude Code. The Desktop App has been
                significantly enhanced with pinnable sections, split view for side-by-side work,
                plan view for tracking multi-step tasks, diff view for reviewing changes, file view,
                and a chapter/table-of-contents navigation system.

                On the agent infrastructure side, Auto Mode introduces a permission classifier that
                evaluates whether actions are destructive or potentially prompt-injection attacks,
                allowing Claude to make permission decisions autonomously. Work Trees -- Dickson's
                self-proclaimed favorite feature -- create isolated Git branches for each feature
                with shared node_modules, enabling true parallel development across multiple features
                simultaneously.

                Auto Memory is a system where Claude automatically manages a memory.md directory
                for each project, accumulating knowledge across sessions so context is never lost.
                Code Review implements a multi-phase, multi-agent review pattern accessible via
                the /ultra-review command. Routines enable automation through cron schedules,
                webhooks, API endpoints, and the /loop command -- sessions that trigger without
                human intervention. Finally, Tool Search provides an indirection layer that lets
                Claude access far more tools than can fit in a single context window.
            """).strip(),
            "transcript_highlights": [
                "Good morning, everyone. I'm Dixon from the Cloud Code team.",
                "I work on plugins and Cloud Code on the web.",
                "Our new features fall into two themes: developer experience and agent infrastructure.",
                "Remote control lets you start a session on your machine and pick it up on your phone.",
                "We've solved the flickering problem with a full-screen virtualized scrollback mode.",
                "Voice mode -- you can now talk to Claude Code hands-free.",
                "The Desktop App now has pin sections, split view, plan view, diff view, and file view.",
                "Auto mode is a new permissions mode where Cloud makes permission decisions on your behalf using a classifier.",
                "It evaluates: is this action destructive? Is this a prompt injection attempt?",
                "Work trees are my favorite feature. Each feature gets its own isolated Git branch.",
                "Shared node_modules means you're not duplicating dependencies across branches.",
                "With auto memory, we let Cloud accumulate knowledge across sessions.",
                "It manages a memory.md directory for each project automatically.",
                "Code review uses a multi-phase, multi-agent pattern. Try /ultra-review.",
                "Routines help you create sessions that trigger without your intervention.",
                "You can set up cron schedules, webhooks, API endpoints.",
                "The /loop command keeps Claude working on a task iteratively.",
                "Tool search is an indirection layer -- more tools than can fit in context.",
                "If you've seen our public change log recently, you'll know that our team ships a lot.",
                "These features work together to make Claude Code not just a tool, but an infrastructure.",
            ],
        },
        {
            "id": "03-memory-dreaming-self-learning-agents",
            "title": "Caching, Advisors, and Running Claude at GitHub Scale",
            "speakers": [
                {"name": "Mario Rodriguez", "role": "CPO, GitHub"},
                {"name": "Brad Abrams", "role": "GitHub"},
            ],
            "actual_speakers": {
                "note": "Despite the video title suggesting Memory/Dreaming content, this session actually features Mario Rodriguez (GitHub CPO) and Brad Abrams discussing prompt caching, the advisor strategy, and operating Claude at GitHub scale.",
                "original_title": "Memory and Dreaming for Self-Learning Agents",
            },
            "video_id": "y5TmF_6o6xk",
            "duration": "~30 min",
            "key_points": [
                "Prompt caching at GitHub scale requires 94-96% cache hit rate for cost efficiency",
                "Dynamic content in system prompt prefix (like UUIDs) invalidates the entire cache",
                "Dynamically loaded tools also invalidate cache -- order and stability matter",
                "Longer context windows are NOT more expensive: less compaction = fewer output tokens",
                "Advisor Strategy: Haiku as executor, Opus as advisor (junior/senior engineer pairing)",
                "'Rubber Duck' critic pattern: inserted after plan drafting, complex implementation, and test writing",
                "Model onboarding process: offline benchmarks, internal dogfooding, shared findings, A/B testing",
                "Measure outcomes, not activity: survival rate is a better metric than acceptance rate",
            ],
            "themes": ["Enterprise Scale", "Caching", "Cost Optimization", "Advisor Pattern", "Metrics"],
            "quotes": [
                {"text": "One percent efficiency on this means millions overall.", "speaker": "Mario Rodriguez"},
                {"text": "You can take a junior model like Haiku and give it access to Opus... very conservatively use those Opus tokens.", "speaker": "Brad Abrams"},
                {"text": "Measure outcomes, not activity. Survival rate is actually an even better metric than acceptance rate.", "speaker": "Mario Rodriguez"},
            ],
            "details": dedent("""
                Mario Rodriguez (GitHub CPO) and Brad Abrams shared hard-won lessons from running
                Claude at GitHub's massive scale -- where even 1% efficiency gains translate to
                millions of dollars in savings.

                The prompt caching deep-dive was the most technically detailed segment. GitHub
                needs a 94-96% cache hit rate to make their economics work. The critical lesson:
                any dynamic content placed in the system prompt prefix -- including UUIDs, timestamps,
                or session identifiers -- invalidates the entire cache for that request. Similarly,
                tools loaded dynamically or in inconsistent order break cache continuity. The team
                learned to keep all dynamic content out of the prefix and maintain strict tool ordering.

                A counterintuitive finding: longer context windows are NOT more expensive in practice.
                When you compact context aggressively (to save input tokens), you force the model to
                regenerate information in its output, which costs far more per token. Letting context
                windows grow naturally actually reduces total cost.

                The Advisor Strategy was the architectural centerpiece. GitHub uses Haiku as the
                primary executor model (fast, cheap) with Opus available as an on-demand advisor --
                analogous to a junior/senior engineer pairing. The "Rubber Duck" critic pattern
                inserts an Opus review at three strategic moments: after plan drafting, after complex
                implementation, and after writing tests. This approach lets GitHub "very conservatively
                use those Opus tokens" while maintaining frontier quality.

                The model onboarding process was notably disciplined: offline benchmarks first, then
                internal dogfooding, shared findings across teams, and finally A/B testing with real
                users. Mario's key metric insight: "Measure outcomes, not activity." Acceptance rate
                (did the user click accept?) is a vanity metric; survival rate (did the code survive
                in the codebase 30 days later?) is what actually matters.
            """).strip(),
            "transcript_highlights": [
                "Please welcome to the stage Chief Product Officer of GitHub, Mario Rodriguez.",
                "Hello, hello everyone. It's great to be back. I love developer conferences.",
                "We're here to have fun and to learn together.",
                "One percent efficiency on this means millions overall.",
                "The number one thing that kills your cache hit rate: dynamic content in your prefix.",
                "UUIDs in the system prompt? That invalidates the entire cache for that request.",
                "Tools loaded dynamically also invalidate cache. Order and stability matter.",
                "Here's the counterintuitive thing: longer context windows are NOT more expensive.",
                "When you compact aggressively, you force the model to regenerate in output tokens.",
                "You can take a junior model like Haiku and give it access to Opus.",
                "Very conservatively use those Opus tokens -- like a senior engineer on call.",
                "We call it the Rubber Duck pattern. Insert a critic after plan drafting.",
                "After complex implementation. After writing tests. Three strategic moments.",
                "Our onboarding process: offline benchmarks, internal dogfooding, shared findings, A/B testing.",
                "Measure outcomes, not activity.",
                "Acceptance rate is a vanity metric. Did the user click accept? So what.",
                "Survival rate -- did the code survive in the codebase 30 days later? That's what matters.",
                "The most important thing is not how fast you can generate code. It's how good the code is.",
                "At our scale, every architectural decision compounds across millions of requests.",
                "This is what running AI at GitHub scale looks like.",
            ],
        },
        {
            "id": "04-caching-harnesses-advisors-github",
            "title": "Getting to Production Faster with Managed Agents",
            "speakers": [
                {"name": "Jess Yan", "role": "Product, Anthropic"},
                {"name": "Lance Martin", "role": "Product, Anthropic"},
            ],
            "actual_speakers": {
                "note": "Despite the video title referencing GitHub caching/advisors, this session actually features Jess Yan and Lance Martin presenting Claude Managed Agents infrastructure, with Pascal's demo and the 'AGI-pilled CEO dashboard'.",
                "original_title": "Caching, Harnesses, and Advisors: Building on Claude at GitHub Scale",
            },
            "video_id": "E9gaQHrw_rg",
            "duration": "~30 min",
            "key_points": [
                "AI exponential is changing agentic development: task horizons are expanding rapidly",
                "1 in 3 developers struggling with context management for agents",
                "Half of developers cite infrastructure concerns as #1 production blocker",
                "Managed Agents = infrastructure + harness + observability out of the box",
                "Event topology: user events, agent events, session events, span events for full tracing",
                "Pascal demo: grocery store analytics agent built on managed agents",
                "Multi-agent orchestration, outcomes-based optimization, memory, and dreaming",
                "Boss Agent demo: 'AGI-pilled CEO dashboard' with outcomes optimization loop",
                "Inner loop (outcomes with managed agents) + outer loop (Claude Code) for iterative improvement",
                "Autonomous improvement: reduced rendering time from 37s to 10s without human intervention",
            ],
            "themes": ["Managed Agents", "Infrastructure", "Multi-agent", "Outcomes", "Observability"],
            "quotes": [
                {"text": "We found that developers were seriously struggling. One in three with context management.", "speaker": "Jess Yan"},
                {"text": "What would the AGI-pilled CEO have at his disposal?", "speaker": "Lance Martin"},
                {"text": "These two things work together really nicely -- an inner loop using outcomes with managed agents, and an outer loop with Cloud Code.", "speaker": "Lance Martin"},
            ],
            "details": dedent("""
                Jess Yan and Lance Martin presented Claude Managed Agents -- Anthropic's answer
                to the infrastructure burden that keeps agentic applications from reaching production.

                Jess opened with the developer pain points their research uncovered: one in three
                developers are seriously struggling with context management for their agents, and
                fully half cite infrastructure concerns as their number-one blocker to production
                deployment. The AI exponential is making task horizons expand rapidly, but developers
                are drowning in the operational complexity of running agents reliably.

                Managed Agents bundles three things that developers previously had to build themselves:
                infrastructure (hosting, scaling, reliability), harnesses (guardrails, tool management,
                state), and observability (event topology with user events, agent events, session events,
                and span events for full distributed tracing). The event topology was particularly
                notable -- it gives developers the same kind of observability for agent runs that
                they expect from traditional APM tools.

                Pascal demonstrated a grocery store analytics agent built entirely on managed agents,
                showing how the infrastructure handles the heavy lifting while the developer focuses
                on business logic.

                Lance then escalated to the advanced features with his "Boss Agent" demo -- a tongue-in-cheek
                "AGI-pilled CEO dashboard" that showed outcomes optimization in action. The key
                architectural insight was the two-loop pattern: an inner loop using outcomes with
                managed agents for rapid iteration on a specific task, and an outer loop using Claude Code
                for broader codebase improvements. Working together, these loops autonomously reduced
                a dashboard's rendering time from 37 seconds to 10 seconds without any human intervention.

                The session also covered multi-agent orchestration (fleets of specialist agents),
                memory (persistent context across sessions), and dreaming (overnight self-improvement
                via session review).
            """).strip(),
            "transcript_highlights": [
                "The AI exponential is changing agentic development faster than most teams can adapt.",
                "We found that developers were seriously struggling. One in three with context management.",
                "Half of developers cite infrastructure concerns as their number one production blocker.",
                "Managed Agents gives you infrastructure, harness, and observability out of the box.",
                "Event topology: user events, agent events, session events, span events.",
                "This gives you the same observability for agent runs that you expect from APM tools.",
                "Pascal built a grocery store analytics agent entirely on managed agents.",
                "The developer focuses on business logic. We handle the infrastructure.",
                "What would the AGI-pilled CEO have at his disposal?",
                "The Boss Agent dashboard: outcomes optimization in action.",
                "Inner loop: outcomes with managed agents for rapid iteration on a specific task.",
                "Outer loop: Claude Code for broader codebase improvements.",
                "These two things work together really nicely.",
                "The dashboard rendering went from 37 seconds to 10 seconds -- autonomously.",
                "No human intervention required. The agent just kept improving.",
                "Multi-agent orchestration: fleets of specialist agents working in parallel.",
                "Memory: persistent context that survives across sessions.",
                "Dreaming: overnight self-improvement by reviewing session histories.",
                "Task horizons are expanding. What took minutes now takes hours of sustained work.",
                "This is what production-ready agent infrastructure looks like.",
            ],
        },
        {
            "id": "05-expanding-toolkit",
            "title": "A Conversation with Dario & Daniela Amodei",
            "speakers": [
                {"name": "Dario Amodei", "role": "CEO, Anthropic"},
                {"name": "Daniela Amodei", "role": "President, Anthropic"},
                {"name": "Ami Vora", "role": "CPO, Anthropic (Moderator)"},
            ],
            "actual_speakers": {
                "note": "Despite the video title 'The Expanding Toolkit,' this session is actually the fireside conversation between Dario and Daniela Amodei, moderated by Ami Vora.",
                "original_title": "The Expanding Toolkit",
            },
            "video_id": "7xco5Qd2Oo8",
            "duration": "~40 min",
            "key_points": [
                "80x annualized revenue growth in Q1 (original plan was 10x)",
                "SpaceX compute deal to address severe capacity constraints",
                "Developers are 'the most important users of Claude'",
                "$1 billion one-person company prediction: 'we got seven more months' in 2026",
                "Shift from single agents to teams of agents to 'country of geniuses in the datacenter'",
                "Amdahl's law applied to AI: speed up coding and security/verification become bottlenecks",
                "Product building in AI: new products that are impossible today 'suddenly light up' with capability jumps",
                "Products reach saturation when models get too good (chatbots saturated, agentic is next frontier)",
                "API never really goes away as a market -- it's foundational",
                "80x internal technical debt from shipping fast; must manage it deliberately",
            ],
            "themes": ["Vision", "Strategy", "Growth", "Leadership", "AI Future"],
            "quotes": [
                {"text": "In the first quarter of this year, we saw 80x growth per year in revenue and usage.", "speaker": "Dario Amodei"},
                {"text": "The most productive teams we see are those where humans and AI are deeply integrated.", "speaker": "Dario Amodei"},
                {"text": "Developers are the most important users of Claude.", "speaker": "Daniela Amodei"},
                {"text": "$1B one-person company... we got seven more months.", "speaker": "Dario Amodei"},
            ],
            "details": dedent("""
                Dario and Daniela Amodei sat down with Ami Vora for a wide-ranging and candid
                fireside conversation that covered Anthropic's explosive growth, strategic vision,
                and the future of AI-powered development.

                The growth numbers were staggering: 80x annualized revenue growth in Q1 2026,
                against an original internal plan of 10x. This hypergrowth drove the SpaceX
                Colossus compute partnership -- Anthropic simply could not meet demand with
                existing infrastructure. Daniela emphasized that "developers are the most important
                users of Claude," framing the entire developer ecosystem as the foundation of
                Anthropic's business.

                Dario revisited his $1 billion one-person company prediction with characteristic
                directness: "we got seven more months" left in 2026 to make it happen. He described
                the progression from single agents to teams of agents to eventually a "country of
                geniuses in the datacenter" -- but cautioned about Amdahl's law: as AI dramatically
                speeds up coding, the bottlenecks shift to security, verification, testing, and
                human judgment. The teams that succeed are those where "humans and AI are deeply
                integrated, not where AI replaces humans."

                The product strategy discussion was illuminating. Dario described how each major
                model capability jump causes certain product categories to "suddenly light up" --
                becoming possible for the first time -- while others reach saturation. Chatbots
                were the first to saturate; agentic products are the current frontier. But the API,
                he noted, "never really goes away as a market" because it underlies everything.

                On the operational side, both acknowledged the 80x internal technical debt that
                accumulates when shipping this fast. They discussed user stories that grounded the
                abstract: someone recovering corrupted wedding photos, another charting their tomato
                plant growth -- reminders that the technology touches real human lives.
            """).strip(),
            "transcript_highlights": [
                "In the first quarter of this year, we saw 80x growth per year in revenue and usage.",
                "We had planned for 10x. We got 80x. That's a good problem to have.",
                "The SpaceX deal was born of necessity. We couldn't meet demand.",
                "Developers are the most important users of Claude.",
                "Every major product we have traces back to the API and the developer ecosystem.",
                "$1B one-person company... we got seven more months.",
                "First single agents. Then teams of agents. Then a country of geniuses in the datacenter.",
                "Amdahl's law: speed up coding, and security and verification become the bottleneck.",
                "The most productive teams we see are those where humans and AI are deeply integrated.",
                "Not where AI replaces humans. Where humans and AI are partners.",
                "Each model capability jump causes new product categories to suddenly light up.",
                "Chatbots were the first to saturate. Agentic is the current frontier.",
                "The API never really goes away as a market. It's foundational.",
                "80x growth means 80x technical debt when you're shipping fast.",
                "Someone used Claude to recover their corrupted wedding photos.",
                "Another person is charting their tomato plant growth with Claude.",
                "These stories remind us that the technology touches real human lives.",
                "You have to build products for where the models will be, not where they are.",
                "Products that are impossible today will suddenly become possible with the next jump.",
                "This is still the beginning.",
            ],
        },
        {
            "id": "06-production-faster-managed-agents",
            "title": "Live Coding: Boris Cherny & Jarred Sumner (Bun)",
            "speakers": [
                {"name": "Boris Cherny", "role": "Head of Claude Code, Anthropic"},
                {"name": "Jarred Sumner", "role": "Creator of Bun"},
            ],
            "actual_speakers": {
                "note": "Despite the video title referencing 'Production Faster with Managed Agents,' this session is actually the live coding session with Boris Cherny and Jarred Sumner demonstrating real-world Claude Code workflows with Bun's Robobun bot.",
                "original_title": "How to Get to Production Faster with Claude Managed Agents",
            },
            "video_id": "DlTCu_pNDHE",
            "duration": "~30 min",
            "key_points": [
                "Bun's 'Robobun' bot auto-reproduces GitHub issues and submits PRs autonomously",
                "Robobun is now a bigger contributor to Bun than Jarred himself",
                "Code review bots (Claude Code Review + CodeRabbit) going back and forth on PRs",
                "CLAUDE.md is critical for agent success: encode patterns, preferences, and project knowledge",
                "Pattern: every time you repeat something to Claude, put it in CLAUDE.md",
                "Auto mode for overnight running (no permission prompts stalling the agent)",
                "No-flicker mode (CLAUDE_CODE_NO_FLICKER=1) for cleaner terminal output",
                "Hill climbing: give the model a metric + verification method and it iterates to convergence",
                "Opus 4.7 is first model where hill-climbing works reliably day-to-day",
                "4 PRs generated live during the session in ~25 minutes",
                "'PRs become suggestions' -- no guilt about not merging generated PRs",
            ],
            "themes": ["Live Demo", "Async Development", "CLAUDE.md", "Hill Climbing", "Robobun"],
            "quotes": [
                {"text": "Robobun is now a bigger contributor to bun than I am.", "speaker": "Jarred Sumner"},
                {"text": "Every time you find yourself repeating something, it should probably go in cloud.md.", "speaker": "Boris Cherny"},
                {"text": "In the last two weeks we've added an HTTP 3 server, HTTP 2 server, fetch support, image processing API.", "speaker": "Jarred Sumner"},
                {"text": "Give it a target, a way to improve, and a way to measure. It'll just keep going until it's done.", "speaker": "Boris Cherny"},
            ],
            "details": dedent("""
                Boris Cherny and Jarred Sumner (creator of Bun) gave the conference's most
                electrifying session -- a live coding demonstration that generated 4 real PRs
                in approximately 25 minutes, showcasing the practical reality of async AI development.

                The star of the show was Robobun, Bun's autonomous bot built on Claude Code.
                Robobun monitors GitHub issues, automatically reproduces bugs, writes fixes,
                and submits pull requests -- all without human intervention. The remarkable reveal:
                Robobun is now a bigger contributor to the Bun codebase than Jarred himself. In
                just the last two weeks, Robobun had contributed an HTTP/3 server, HTTP/2 server,
                fetch support, and an image processing API.

                The session was a masterclass in practical Claude Code usage patterns. CLAUDE.md
                emerged as the single most important file for agent success -- Boris's rule of
                thumb: "every time you find yourself repeating something, it should probably go
                in cloud.md." They demonstrated auto mode for overnight runs (eliminating
                permission prompts that would stall the agent) and no-flicker mode
                (CLAUDE_CODE_NO_FLICKER=1) for cleaner terminal output.

                The most technically significant pattern was hill climbing: give the model a target
                metric, a way to improve, and a way to measure results, and "it'll just keep going
                until it's done." Boris noted that Opus 4.7 is the first model where this technique
                works reliably for day-to-day development. The approach transforms Claude Code
                from a tool you prompt into a system that autonomously optimizes toward a goal.

                Code review bots (Claude Code Review and CodeRabbit) were shown going back and
                forth on PRs, creating a feedback loop between AI reviewers. A philosophical shift
                was articulated: "PRs become suggestions" -- there should be no guilt about not
                merging a generated PR, because the cost of generating it is nearly zero.
            """).strip(),
            "transcript_highlights": [
                "Let me show you how we actually use Claude Code day to day at Bun.",
                "Robobun is now a bigger contributor to bun than I am.",
                "It monitors GitHub issues, reproduces bugs, writes fixes, and submits PRs.",
                "All without human intervention. It just runs.",
                "In the last two weeks we've added an HTTP 3 server, HTTP 2 server, fetch support, image processing API.",
                "Every time you find yourself repeating something, it should probably go in cloud.md.",
                "CLAUDE.md is the single most important file for agent success.",
                "Auto mode -- no permission prompts. The agent just keeps going overnight.",
                "CLAUDE_CODE_NO_FLICKER=1 for cleaner terminal output.",
                "Give it a target, a way to improve, and a way to measure.",
                "It'll just keep going until it's done.",
                "Opus 4.7 is the first model where hill climbing really works day-to-day.",
                "We're generating PRs live right now. Four so far in about 25 minutes.",
                "Claude Code Review and CodeRabbit are going back and forth on this PR.",
                "PRs become suggestions. No guilt about not merging.",
                "The cost of generating a PR is nearly zero now.",
                "This is the async development future: wake up to PRs ready to merge.",
                "The code review bots create a feedback loop between AI reviewers.",
                "This isn't a demo. This is how we actually work.",
                "Let's see if we can get one more PR in before we run out of time.",
            ],
        },
        {
            "id": "07-conversation-dario-daniela-amodei",
            "title": "Startup Panel: Harvey, Cognition/Devon, and Gamma",
            "speakers": [
                {"name": "Nico", "role": "Harvey (Legal AI)"},
                {"name": "Walden", "role": "Cognition / Devon"},
                {"name": "Deni", "role": "Gamma (Presentations)"},
                {"name": "Beth Robertson", "role": "Anthropic (Moderator)"},
            ],
            "actual_speakers": {
                "note": "Despite the video title referencing a Dario/Daniela conversation, this session is actually a startup panel featuring Harvey (legal AI), Cognition/Devon (autonomous agents), and Gamma (70M-user presentation tool), moderated by Beth Robertson.",
                "original_title": "A Conversation with Dario Amodei & Daniela Amodei",
            },
            "video_id": "OFDm3T7pVlc",
            "duration": "~35 min",
            "key_points": [
                "Harvey: bet early on model capabilities improving fast enough for legal vertical",
                "Cognition/Devon: built autonomous agents before the concept existed; 'our product didn't work when we first came up with it'",
                "Gamma: 70 million users, MCP as acquisition channel, agent-mediated communication",
                "Each model inflection required complete re-architecture of the product",
                "Cognition: 5-7x growth in agent usage from 2025 to 2026",
                "'A specialized agent is just a very nice generalized agent with the right skills and tools'",
                "Startup wisdom: 'ship it before it's ready,' 'prioritize hiring great people,' 'seek uncomfortability'",
            ],
            "themes": ["Startups", "Legal AI", "Autonomous Agents", "Product Strategy", "Growth"],
            "quotes": [
                {"text": "Our product didn't work when we first came up with it.", "speaker": "Walden (Cognition)"},
                {"text": "A specialized agent is just a very nice generalized agent with the right skills and tools.", "speaker": "Walden (Cognition)"},
                {"text": "Ship it before it's ready.", "speaker": "Panel consensus"},
                {"text": "Each model inflection required a complete re-architecture.", "speaker": "Nico (Harvey)"},
            ],
            "details": dedent("""
                Three of the most prominent AI-native startups -- Harvey (legal AI), Cognition/Devon
                (autonomous coding agents), and Gamma (AI presentations, 70M users) -- joined
                moderator Beth Robertson for a candid panel on building products on rapidly
                evolving AI foundations.

                Nico from Harvey described the legal AI company's early bet: that model capabilities
                would improve fast enough to make a legal vertical product viable before competitors
                could catch up. Each model capability inflection -- from GPT-4 to Claude 3 to
                Opus 4.7 -- required a complete re-architecture of their product, but the bet
                paid off because each generation unlocked new legal workflows.

                Walden from Cognition (makers of Devon, the autonomous coding agent) shared the
                most contrarian take: they built an autonomous agent product before autonomous agents
                were a recognized category. "Our product didn't work when we first came up with it" --
                they were literally waiting for models to catch up to their vision. From 2025 to 2026,
                they saw 5-7x growth in agent usage. His key insight: "A specialized agent is just
                a very nice generalized agent with the right skills and tools."

                Deni from Gamma described their journey to 70 million users, highlighting MCP as
                a powerful acquisition channel and the emerging concept of agent-mediated communication --
                where agents interact with products on behalf of users, fundamentally changing
                distribution models.

                The panel converged on several startup principles: ship it before it's ready (because
                the model improvements will bail you out), prioritize hiring great people (AI changes
                everything except the importance of talent), and actively seek uncomfortability (the
                AI landscape changes too fast for comfort zones).
            """).strip(),
            "transcript_highlights": [
                "We bet that model capabilities would improve fast enough. That bet paid off.",
                "Our product didn't work when we first came up with it.",
                "We were literally waiting for the models to catch up to our vision.",
                "Each model inflection required a complete re-architecture of the product.",
                "From GPT-4 to Claude 3 to Opus 4.7 -- each one unlocked new workflows.",
                "5 to 7x growth in agent usage from 2025 to 2026.",
                "A specialized agent is just a very nice generalized agent with the right skills and tools.",
                "Gamma has 70 million users now. MCP has been a powerful acquisition channel.",
                "Agent-mediated communication -- agents interacting with products on behalf of users.",
                "That changes distribution models fundamentally.",
                "Ship it before it's ready. The model improvements will bail you out.",
                "Prioritize hiring great people. AI changes everything except the importance of talent.",
                "Seek uncomfortability. The AI landscape changes too fast for comfort zones.",
                "The legal vertical is perfect for AI because stakes are high and volume is massive.",
                "Every model generation unlocked new legal workflows we couldn't do before.",
                "Devon started as an idea that the technology couldn't support yet.",
                "We built the product and waited. That takes a certain kind of conviction.",
                "The specialized vs generalized agent debate is a false dichotomy.",
                "Give a generalized agent the right skills and tools, and it becomes specialized.",
                "Building on Claude means building on a foundation that gets better every quarter.",
            ],
        },
        {
            "id": "08-live-coding-boris-jarred",
            "title": "Angela Jiang & Guillermo Rauch: Vercel and the Agent Infrastructure",
            "speakers": [
                {"name": "Angela Jiang", "role": "Product, Anthropic"},
                {"name": "Guillermo Rauch", "role": "CEO, Vercel"},
            ],
            "actual_speakers": {
                "note": "Despite the video title referencing Boris/Jarred live coding, this session is actually a conversation between Angela Jiang and Guillermo Rauch (Vercel CEO) about agent infrastructure, VZero, and the future of autonomous companies.",
                "original_title": "Live Coding Session with Boris Cherny and Jarred Sumner",
            },
            "video_id": "bJKdXhnw7NU",
            "duration": "~30 min",
            "key_points": [
                "Vercel mission: bridge the gap from idea to reality, now with agent infrastructure",
                "AI gateway economics: Opus tokens = 20% of usage but 70% of spend",
                "'People really chase the best intelligence they can find'",
                "VZero backed by Claude Code Fast mode; 1/3 of Vercel's total signups now from VZero",
                "Sandbox as key concept: 'give each agent its own computer'",
                "DeepSec: Claude Code + Codex running in parallel sandboxes finding security bugs",
                "Agent browser CLI for visual debugging of agent-generated applications",
                "'Autonomous companies' as the next evolution beyond autonomous coding",
                "Internal 'software factory' culture; design factory 'Leap'",
                "Smarter models paradoxically simplify architecture: fewer workarounds needed",
            ],
            "themes": ["Agent Infrastructure", "VZero", "Vercel", "Sandboxes", "Security", "Autonomous"],
            "quotes": [
                {"text": "People really chase the best intelligence they can find.", "speaker": "Guillermo Rauch"},
                {"text": "One of the things striking to us is because this model is smarter, we could simplify the architecture.", "speaker": "Guillermo Rauch"},
                {"text": "We're now firmly in this world where not only can you ship software, but you can create the most ergonomic tools for your own team.", "speaker": "Guillermo Rauch"},
            ],
            "details": dedent("""
                Angela Jiang and Guillermo Rauch (Vercel CEO) explored the intersection of
                Anthropic's models and Vercel's developer infrastructure, painting a picture of
                the emerging "autonomous company."

                Guillermo shared Vercel's AI gateway economics: Opus tokens represent just 20% of
                total usage but account for 70% of spend -- yet customers overwhelmingly choose
                the most capable model. "People really chase the best intelligence they can find."
                This validates Anthropic's strategy of continuing to push frontier capability.

                VZero, Vercel's AI product builder backed by Claude Code Fast mode, has become a
                major growth driver -- accounting for one-third of Vercel's total signups. The
                product demonstrates the "idea to reality" bridge that Vercel envisions, with
                users going from concept to deployed application in minutes.

                The sandbox concept emerged as architecturally central: "give each agent its own
                computer." Each agent runs in an isolated environment where it can freely install
                packages, run servers, and modify code without affecting other agents or production.
                This isolation enables DeepSec, where Claude Code and Codex run in parallel sandboxes
                hunting for security vulnerabilities -- a competition between AI systems that finds
                bugs neither would catch alone.

                A counterintuitive observation: smarter models actually simplify architecture.
                "Because this model is smarter, we could simplify the architecture" -- fewer
                prompt-engineering workarounds, less scaffolding, more direct problem-solving.
                Guillermo described the agent browser CLI for visual debugging of agent-generated
                applications and his vision of "autonomous companies" where every team builds their
                own internal tools with AI. Vercel's own "software factory" culture and design
                factory "Leap" exemplify this approach.
            """).strip(),
            "transcript_highlights": [
                "Vercel's mission is to bridge the gap from idea to reality.",
                "Now we're doing that with agent infrastructure.",
                "Opus tokens are 20% of usage but 70% of spend.",
                "People really chase the best intelligence they can find.",
                "VZero is backed by Claude Code Fast mode.",
                "One-third of Vercel's total signups now come from VZero.",
                "Give each agent its own computer. That's the sandbox concept.",
                "Isolation means agents can freely install, run, modify without affecting production.",
                "DeepSec: Claude Code and Codex running in parallel sandboxes finding security bugs.",
                "A competition between AI systems that finds bugs neither would catch alone.",
                "One of the things striking to us: because this model is smarter, we could simplify the architecture.",
                "Fewer prompt engineering workarounds. Less scaffolding. More direct problem solving.",
                "The agent browser CLI gives you visual debugging of agent-generated applications.",
                "Autonomous companies -- where every team builds their own internal tools with AI.",
                "We're now firmly in this world where you can create the most ergonomic tools for your own team.",
                "Our internal software factory culture means everyone ships.",
                "Leap is our design factory. Design and engineering working at AI speed.",
                "The idea-to-reality bridge is getting shorter with every model generation.",
                "Users go from concept to deployed application in minutes.",
                "This is what the future of software development infrastructure looks like.",
            ],
        },
        {
            "id": "09-managed-agents-asana-ai",
            "title": "Machine Tools for Agent-Built Software: Datadog's Temper",
            "speakers": [
                {"name": "Sesh Malah", "role": "VP of Engineering, Datadog"},
            ],
            "actual_speakers": {
                "note": "Despite the video title referencing Asana AI Teammates, this session is actually Sesh Malah from Datadog presenting 'Machine Tools for Agent-Built Software' and the Temper system.",
                "original_title": "Building with Claude Managed Agents and Asana AI Teammates",
            },
            "video_id": "EdmuYPBt_EM",
            "duration": "~25 min",
            "key_points": [
                "Manufacturing metaphor: jigs, fixtures, gauges enable precision in software the way they do in manufacturing",
                "Progression: Courier (1 year human-built) to Helix (Kafka replacement built in 3 days with Claude Code)",
                "Bits Evolve: evolutionary optimization harness inspired by AlphaEvolve",
                "90% of Datadog (3,000 engineers) used AI coding tools for production code; 2/3 used Claude Code",
                "Temper: a 'machine tool' producing precise specifications via formal state machines",
                "Dark factory concept: agents keep working without humans on the factory floor",
                "Formal state transitions, policy gates, effect systems, and verifier cascades",
                "Helix shadowing production Kafka: 2-5x cheaper with equivalent reliability",
            ],
            "themes": ["Machine Tools", "Manufacturing", "Datadog", "Temper", "Formal Verification"],
            "quotes": [
                {"text": "90% of DataDog used AI coding tools for production code. That's roughly 3000 engineers. Cloud Code drove at least two thirds of that.", "speaker": "Sesh Malah"},
                {"text": "It took one year to build Courier. It took three days to build Kafka.", "speaker": "Sesh Malah"},
                {"text": "The human role becomes designing the factory and the constraints and the outcomes and the verification loop.", "speaker": "Sesh Malah"},
            ],
            "details": dedent("""
                Sesh Malah from Datadog delivered the conference's most intellectually ambitious
                talk, drawing a sustained analogy between precision manufacturing tools and the
                infrastructure needed for agent-built software.

                He opened with physical manufacturing artifacts -- jigs, fixtures, gauges, and molds --
                that enable humans to produce precise and repeatable machine parts for nuclear reactors
                and lunar landing modules. His thesis: software development with AI agents needs
                equivalent "machine tools" to produce precise and reliable code.

                The progression at Datadog made the case concrete. Courier, their existing message
                delivery system, took one year to build with human engineers. Helix, a Kafka
                replacement, was built in just three days using Claude Code. Helix is now shadowing
                production Kafka traffic and showing 2-5x cost reduction with equivalent reliability.
                "It took one year to build Courier. It took three days to build Kafka" became the
                talk's defining moment.

                Bits Evolve, inspired by DeepMind's AlphaEvolve, is an evolutionary optimization
                harness where populations of code variants compete and evolve against fitness
                functions -- natural selection for software.

                The scale of AI adoption at Datadog was remarkable: 90% of the company's roughly
                3,000 engineers used AI coding tools for production code, with Claude Code driving
                at least two-thirds of that usage.

                Temper, the centerpiece system, is a "machine tool" that produces precise specifications
                using formal state machines, policy gates, effect systems, and verifier cascades.
                It enforces formal state transitions so that agent-generated code must provably
                satisfy specifications before being accepted.

                The talk culminated in the "dark factory" concept: factories where machines produce
                goods without humans on the factory floor. In software, this means agents working
                autonomously with the right machine tools, while "the human role becomes designing
                the factory and the constraints and the outcomes and the verification loop."
            """).strip(),
            "transcript_highlights": [
                "Please welcome to the stage VP of Engineering of DataDog, Sesh Malah.",
                "What's on the slide? Jigs, fixtures, gauges -- tools for precision manufacturing.",
                "These produce precise and repeatable machine parts. Nuclear reactors. Lunar landing modules.",
                "Software needs equivalent machine tools for agent-built code.",
                "It took one year to build Courier. It took three days to build Kafka.",
                "Helix is shadowing production Kafka right now. 2-5x cheaper.",
                "90% of DataDog used AI coding tools for production code.",
                "That's roughly 3,000 engineers. Cloud Code drove at least two thirds.",
                "Bits Evolve is inspired by AlphaEvolve. Evolutionary optimization for code.",
                "Populations of code variants compete and evolve against fitness functions.",
                "Natural selection for software.",
                "Temper produces precise specifications using formal state machines.",
                "Policy gates. Effect systems. Verifier cascades.",
                "Agent-generated code must provably satisfy specifications before acceptance.",
                "The dark factory: machines produce goods without humans on the factory floor.",
                "In software, agents work autonomously with the right machine tools.",
                "The human role becomes designing the factory.",
                "The constraints. The outcomes. The verification loop.",
                "This is what industrial-grade AI coding looks like at scale.",
                "We're not replacing engineers. We're giving them machine tools.",
            ],
        },
    ],
}


# ─── HTML Template Components ────────────────────────────────────────────────

DESIGN_SYSTEM_CSS = """
:root {
    --bg-primary: #faf8f5;
    --bg-secondary: #f0ece4;
    --bg-card: #ffffff;
    --bg-code: #1a1a2e;
    --bg-quote: #fdf6ee;
    --text-primary: #2d2d2d;
    --text-secondary: #5a5a5a;
    --text-tertiary: #8a8a8a;
    --text-inverse: #f0ece4;
    --accent-primary: #c45d3e;
    --accent-secondary: #3d6b5e;
    --accent-tertiary: #5b7fa5;
    --accent-highlight: #d4a853;
    --accent-purple: #7c5cbf;
    --border-light: #e0dcd4;
    --border-medium: #c8c2b6;
    --shadow-sm: 0 1px 3px rgba(0,0,0,0.06);
    --shadow-md: 0 4px 12px rgba(0,0,0,0.08);
    --shadow-lg: 0 8px 24px rgba(0,0,0,0.12);
    --radius-sm: 6px;
    --radius-md: 10px;
    --radius-lg: 16px;
    --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, sans-serif;
    --font-mono: 'JetBrains Mono', 'Fira Code', 'SF Mono', monospace;
}

* { margin: 0; padding: 0; box-sizing: border-box; }

body {
    font-family: var(--font-sans);
    background: var(--bg-primary);
    color: var(--text-primary);
    line-height: 1.7;
    -webkit-font-smoothing: antialiased;
}

.wrap {
    max-width: 1100px;
    margin: 0 auto;
    padding: 0 clamp(1rem, 4vw, 3rem);
}

h1, h2, h3 { line-height: 1.3; font-weight: 700; }
h1 { font-size: clamp(1.8rem, 4vw, 2.6rem); letter-spacing: -0.02em; }
h2 { font-size: clamp(1.3rem, 3vw, 1.8rem); letter-spacing: -0.01em; }
h3 { font-size: clamp(1.05rem, 2vw, 1.25rem); }

a { color: var(--accent-primary); text-decoration: none; transition: color 0.2s; }
a:hover { color: var(--accent-secondary); }

.badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.03em;
    text-transform: uppercase;
}
.badge-accent { background: var(--accent-primary); color: white; }
.badge-green { background: var(--accent-secondary); color: white; }
.badge-blue { background: var(--accent-tertiary); color: white; }
.badge-gold { background: var(--accent-highlight); color: var(--text-primary); }
.badge-purple { background: var(--accent-purple); color: white; }
.badge-outline { border: 1.5px solid var(--border-medium); color: var(--text-secondary); }

.card {
    background: var(--bg-card);
    border: 1px solid var(--border-light);
    border-radius: var(--radius-md);
    padding: clamp(1.2rem, 3vw, 2rem);
    box-shadow: var(--shadow-sm);
    transition: transform 0.2s, box-shadow 0.2s;
}
.card:hover {
    transform: translateY(-2px);
    box-shadow: var(--shadow-md);
}

.grid-2 { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1.5rem; }
.grid-3 { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1.5rem; }

.tag-row { display: flex; flex-wrap: wrap; gap: 0.5rem; margin: 0.75rem 0; }

/* Tabs */
.tabs { display: flex; gap: 0.25rem; border-bottom: 2px solid var(--border-light); margin-bottom: 1.5rem; overflow-x: auto; }
.tab {
    padding: 0.6rem 1.2rem;
    cursor: pointer;
    border-bottom: 2px solid transparent;
    margin-bottom: -2px;
    font-weight: 500;
    color: var(--text-secondary);
    transition: all 0.2s;
    white-space: nowrap;
    background: none;
    border-top: none;
    border-left: none;
    border-right: none;
    font-family: inherit;
    font-size: inherit;
}
.tab:hover { color: var(--text-primary); }
.tab.active { color: var(--accent-primary); border-bottom-color: var(--accent-primary); }
.tab-panel { display: none; }
.tab-panel.active { display: block; }

/* Collapsible */
details { margin: 0.75rem 0; }
details summary {
    cursor: pointer;
    font-weight: 600;
    padding: 0.75rem 1rem;
    color: var(--accent-primary);
    list-style: none;
    background: var(--bg-secondary);
    border-radius: var(--radius-sm);
    transition: background 0.2s;
}
details summary:hover { background: var(--border-light); }
details summary::before { content: '\\25B8  '; transition: transform 0.2s; }
details[open] summary::before { content: '\\25BE  '; }
details[open] summary { border-radius: var(--radius-sm) var(--radius-sm) 0 0; }
details > div {
    padding: 1.25rem 1.5rem;
    border: 1px solid var(--border-light);
    border-top: none;
    border-radius: 0 0 var(--radius-sm) var(--radius-sm);
    background: var(--bg-card);
}

/* Header */
.hero {
    padding: clamp(2rem, 6vw, 4rem) 0;
    border-bottom: 1px solid var(--border-light);
}
.hero .meta { color: var(--text-secondary); margin-top: 0.5rem; }

/* Quote block */
.quote-block {
    border-left: 4px solid var(--accent-primary);
    padding: 1.25rem 1.75rem;
    margin: 1rem 0;
    background: var(--bg-quote);
    border-radius: 0 var(--radius-md) var(--radius-md) 0;
    position: relative;
}
.quote-block::before {
    content: '\\201C';
    font-size: 3.5rem;
    color: var(--accent-primary);
    opacity: 0.2;
    position: absolute;
    top: -0.25rem;
    left: 0.5rem;
    font-family: Georgia, serif;
    line-height: 1;
}
.quote-text {
    font-size: 1.05rem;
    font-style: italic;
    color: var(--text-primary);
    line-height: 1.7;
    padding-left: 1rem;
}
.quote-attribution {
    font-size: 0.85rem;
    color: var(--accent-primary);
    font-weight: 600;
    margin-top: 0.5rem;
    padding-left: 1rem;
    font-style: normal;
}

/* Legacy quote (simple) */
.quote {
    border-left: 4px solid var(--accent-primary);
    padding: 1rem 1.5rem;
    margin: 1.5rem 0;
    background: var(--bg-secondary);
    border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
    font-style: italic;
    color: var(--text-secondary);
}

/* Key point list */
.kp-list { list-style: none; padding: 0; }
.kp-list li {
    padding: 0.6rem 0 0.6rem 1.5rem;
    position: relative;
    border-bottom: 1px solid var(--border-light);
}
.kp-list li:last-child { border-bottom: none; }
.kp-list li::before {
    content: '\\2192';
    position: absolute;
    left: 0;
    color: var(--accent-primary);
    font-weight: bold;
}

/* Transcript highlight list */
.transcript-lines { list-style: none; padding: 0; }
.transcript-lines li {
    padding: 0.5rem 0 0.5rem 1.25rem;
    position: relative;
    font-size: 0.9rem;
    color: var(--text-secondary);
    line-height: 1.6;
    border-bottom: 1px dotted var(--border-light);
}
.transcript-lines li:last-child { border-bottom: none; }
.transcript-lines li::before {
    content: '\\25AA';
    position: absolute;
    left: 0;
    color: var(--accent-tertiary);
    font-size: 0.7rem;
    top: 0.7rem;
}

/* Speaker mismatch note */
.actual-speakers-note {
    background: linear-gradient(135deg, #fef3c7, #fdf6ee);
    border: 1px solid #f59e0b;
    border-left: 4px solid #f59e0b;
    border-radius: var(--radius-sm);
    padding: 1rem 1.25rem;
    margin: 1rem 0;
    font-size: 0.9rem;
    color: var(--text-secondary);
}
.actual-speakers-note strong {
    color: #92400e;
}

/* Session summary paragraphs */
.session-summary p {
    margin-bottom: 1rem;
    line-height: 1.85;
}
.session-summary p:last-child { margin-bottom: 0; }

/* Footer */
.footer {
    padding: 2rem 0;
    margin-top: 3rem;
    border-top: 1px solid var(--border-light);
    color: var(--text-tertiary);
    font-size: 0.85rem;
    text-align: center;
}

@media (max-width: 640px) {
    .grid-2, .grid-3 { grid-template-columns: 1fr; }
    .tabs { gap: 0; }
    .tab { padding: 0.5rem 0.8rem; font-size: 0.9rem; }
    .quote-block { padding: 1rem 1.25rem; }
    .quote-text { font-size: 0.95rem; }
}
"""


def generate_index_html() -> str:
    """Generate the main conference overview page."""
    sessions = CONFERENCE_DATA["sessions"]
    announcements = CONFERENCE_DATA["major_announcements"]

    announcement_items = "\n".join(
        f'<li>{a}</li>' for a in announcements
    )

    session_cards = ""
    for i, s in enumerate(sessions):
        themes = "".join(
            f'<span class="badge badge-outline">{t}</span>' for t in s["themes"]
        )
        speakers = ", ".join(sp["name"] for sp in s["speakers"])
        # Show actual title note if session has mismatched content
        title_display = s["title"]
        session_cards += f"""
        <a href="{s['id']}.html" class="card" style="text-decoration:none; color:inherit;">
            <div style="display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:0.5rem;">
                <span class="badge badge-accent">Session {i+1}</span>
                <span style="color:var(--text-tertiary); font-size:0.85rem;">{s['duration']}</span>
            </div>
            <h3 style="margin:0.5rem 0;">{title_display}</h3>
            <p style="color:var(--text-secondary); font-size:0.9rem; margin-bottom:0.75rem;">{speakers}</p>
            <div class="tag-row">{themes}</div>
        </a>
        """

    # SVG timeline
    timeline_svg = _generate_timeline_svg(sessions)

    # Announcement grid
    ann_cards = ""
    icons = ["&#128640;", "&#9889;", "&#128295;", "&#127912;", "&#129302;", "&#128202;", "&#128274;", "&#128188;", "&#127760;", "&#10024;"]
    for i, a in enumerate(announcements):
        ann_cards += f"""
        <div class="card" style="padding:1rem;">
            <div style="font-size:1.5rem; margin-bottom:0.5rem;">{icons[i % len(icons)]}</div>
            <p style="font-size:0.9rem; font-weight:500;">{html.escape(a)}</p>
        </div>
        """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Code with Claude SF 2026 -- Conference Summary</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>{DESIGN_SYSTEM_CSS}
    .stat-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 1rem; margin: 2rem 0; }}
    .stat {{ text-align: center; padding: 1.5rem; }}
    .stat-value {{ font-size: 2rem; font-weight: 800; color: var(--accent-primary); }}
    .stat-label {{ font-size: 0.85rem; color: var(--text-secondary); margin-top: 0.25rem; }}
    .takeaway-icon {{ font-size: 2rem; margin-bottom: 0.75rem; }}
    </style>
</head>
<body>
    <div class="wrap">
        <div class="hero">
            <div class="badge badge-accent" style="margin-bottom:1rem;">May 6, 2026 -- San Francisco</div>
            <h1>Code with Claude 2026</h1>
            <p class="meta" style="font-size:1.1rem; max-width:700px;">
                A comprehensive summary of Anthropic's developer conference --
                hands-on workshops, live demos, and conversations with the teams behind Claude.
                Content verified against actual Whisper transcripts.
            </p>
        </div>

        <!-- Stats -->
        <div class="stat-grid">
            <div class="card stat">
                <div class="stat-value">17x</div>
                <div class="stat-label">API Volume Growth YoY</div>
            </div>
            <div class="card stat">
                <div class="stat-value">80x</div>
                <div class="stat-label">Revenue Growth (Dario)</div>
            </div>
            <div class="card stat">
                <div class="stat-value">2x</div>
                <div class="stat-label">Rate Limits Doubled</div>
            </div>
            <div class="card stat">
                <div class="stat-value">300+</div>
                <div class="stat-label">Megawatts New Compute</div>
            </div>
            <div class="card stat">
                <div class="stat-value">3,000</div>
                <div class="stat-label">Datadog Engineers on Claude</div>
            </div>
            <div class="card stat">
                <div class="stat-value">9</div>
                <div class="stat-label">Sessions</div>
            </div>
        </div>

        <!-- Tabs: Overview / Sessions / Timeline -->
        <div class="tabs" role="tablist">
            <button class="tab active" onclick="switchTab(event, 'overview')" role="tab">Overview</button>
            <button class="tab" onclick="switchTab(event, 'sessions')" role="tab">All Sessions</button>
            <button class="tab" onclick="switchTab(event, 'announcements')" role="tab">Announcements</button>
            <button class="tab" onclick="switchTab(event, 'quotes')" role="tab">Best Quotes</button>
            <button class="tab" onclick="switchTab(event, 'timeline')" role="tab">Timeline</button>
        </div>

        <!-- Overview Tab -->
        <div id="overview" class="tab-panel active">
            <h2 style="margin-bottom:1rem;">Conference Highlights</h2>
            <p style="color:var(--text-secondary); margin-bottom:2rem; line-height:1.8;">
                Code with Claude 2026 was the first stop of a three-city developer conference tour
                (San Francisco &#8594; London &#8594; Tokyo). The event featured nine sessions covering
                infrastructure scale (17x API growth, SpaceX compute partnership), new Claude Code
                features (auto mode, work trees, routines), managed agents (orchestration, outcomes,
                dreaming), live coding demos, executive conversations, and deep dives from GitHub,
                Vercel, Datadog, and AI-native startups Harvey, Cognition, and Gamma.
            </p>

            <h3 style="margin-bottom:1rem;">Top Takeaways</h3>
            <div class="grid-2">
                <div class="card">
                    <div class="takeaway-icon">&#9889;</div>
                    <h3 style="color:var(--accent-primary);">Async Development is the Future</h3>
                    <p style="color:var(--text-secondary); font-size:0.9rem; margin-top:0.5rem;">
                        Boris Cherny demonstrated Routines -- higher-order prompts that enable
                        overnight automation. "The default isn't 'I'm going to prompt Claude Code.'
                        The default is 'I will have Claude prompt Claude Code.'" Robobun, Bun's
                        autonomous bot, is now a bigger contributor than Jarred Sumner himself.
                    </p>
                </div>
                <div class="card">
                    <div class="takeaway-icon">&#128200;</div>
                    <h3 style="color:var(--accent-secondary);">80x Growth, 17x API Volume</h3>
                    <p style="color:var(--text-secondary); font-size:0.9rem; margin-top:0.5rem;">
                        Dario Amodei revealed 80x annualized revenue growth in Q1 (planned for 10x).
                        API volume up 17x YoY. The SpaceX Colossus deal (300+ MW, 220K+ GPUs) was
                        born of necessity -- they simply could not meet demand. Developers are
                        "the most important users of Claude."
                    </p>
                </div>
                <div class="card">
                    <div class="takeaway-icon">&#128295;</div>
                    <h3 style="color:var(--accent-tertiary);">Machine Tools for AI Code</h3>
                    <p style="color:var(--text-secondary); font-size:0.9rem; margin-top:0.5rem;">
                        Datadog's Sesh Malah drew a powerful analogy: agent-built software needs
                        "machine tools" like manufacturing has jigs and fixtures. Their Temper system
                        uses formal state machines and verifier cascades. Result: "It took one year
                        to build Courier. It took three days to build Kafka."
                    </p>
                </div>
                <div class="card">
                    <div class="takeaway-icon">&#129302;</div>
                    <h3 style="color:var(--accent-highlight);">Agents That Dream and Improve</h3>
                    <p style="color:var(--text-secondary); font-size:0.9rem; margin-top:0.5rem;">
                        Managed Agents launched with dreaming (overnight self-improvement), outcomes
                        (rubric-based optimization), and multi-agent orchestration. The "Lumara"
                        demo showed agents autonomously reviewing sessions. Lance Martin's Boss Agent
                        reduced dashboard rendering from 37s to 10s without human intervention.
                    </p>
                </div>
                <div class="card">
                    <div class="takeaway-icon">&#128736;</div>
                    <h3 style="color:var(--accent-purple);">Scale Meets Quality at GitHub</h3>
                    <p style="color:var(--text-secondary); font-size:0.9rem; margin-top:0.5rem;">
                        GitHub's Advisor Strategy uses Haiku as executor with Opus as on-demand advisor --
                        like junior/senior engineer pairing. The "Rubber Duck" critic pattern inserts
                        review at three strategic moments. Key metric insight: "Measure outcomes,
                        not activity. Survival rate, not acceptance rate."
                    </p>
                </div>
                <div class="card">
                    <div class="takeaway-icon">&#128640;</div>
                    <h3 style="color:var(--accent-primary);">Startups Betting on the Exponential</h3>
                    <p style="color:var(--text-secondary); font-size:0.9rem; margin-top:0.5rem;">
                        Harvey, Cognition/Devon, and Gamma (70M users) shared how they built products
                        on rapidly evolving AI. Cognition's Walden: "Our product didn't work when we
                        first came up with it" -- they waited for models to catch up. Each model
                        inflection required complete re-architecture.
                    </p>
                </div>
            </div>
        </div>

        <!-- Sessions Tab -->
        <div id="sessions" class="tab-panel">
            <h2 style="margin-bottom:1.5rem;">All Sessions</h2>
            <div class="grid-2">
                {session_cards}
            </div>
        </div>

        <!-- Announcements Tab -->
        <div id="announcements" class="tab-panel">
            <h2 style="margin-bottom:1.5rem;">Major Announcements</h2>
            <div class="grid-3">
                {ann_cards}
            </div>
        </div>

        <!-- Best Quotes Tab -->
        <div id="quotes" class="tab-panel">
            <h2 style="margin-bottom:1.5rem;">Best Quotes from the Conference</h2>
            {_generate_best_quotes_html()}
        </div>

        <!-- Timeline Tab -->
        <div id="timeline" class="tab-panel">
            <h2 style="margin-bottom:1.5rem;">Session Flow</h2>
            {timeline_svg}
        </div>

        <div class="footer">
            <p>Generated from conference recaps, session data, and verified Whisper transcripts -- Code with Claude SF 2026</p>
            <p style="margin-top:0.5rem;">
                Sources:
                <a href="https://claude.com/code-with-claude/san-francisco">claude.com</a> &middot;
                <a href="https://simonwillison.net/2026/May/6/code-w-claude-2026/">Simon Willison</a> &middot;
                <a href="https://blakecrosley.com/blog/code-with-claude-sf-2026-recap">Blake Crosley</a>
            </p>
        </div>
    </div>

    <script>
    function switchTab(e, panelId) {{
        document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
        document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
        e.target.classList.add('active');
        document.getElementById(panelId).classList.add('active');
    }}
    </script>
</body>
</html>"""


def _generate_best_quotes_html() -> str:
    """Generate a curated selection of the best quotes across all sessions."""
    # Hand-picked best quotes from across the conference
    top_quotes = [
        ("In the first quarter of this year, we saw 80x growth per year in revenue and usage.", "Dario Amodei", "CEO, Anthropic"),
        ("Developers are the most important users of Claude.", "Daniela Amodei", "President, Anthropic"),
        ("Robobun is now a bigger contributor to bun than I am.", "Jarred Sumner", "Creator of Bun"),
        ("It took one year to build Courier. It took three days to build Kafka.", "Sesh Malah", "VP Engineering, Datadog"),
        ("The default isn't 'I'm going to prompt Claude Code.' The default is 'I will have Claude prompt Claude Code.'", "Boris Cherny", "Head of Claude Code"),
        ("One percent efficiency on this means millions overall.", "Mario Rodriguez", "CPO, GitHub"),
        ("People really chase the best intelligence they can find.", "Guillermo Rauch", "CEO, Vercel"),
        ("Our product didn't work when we first came up with it.", "Walden", "Cognition / Devon"),
        ("Measure outcomes, not activity. Survival rate is actually an even better metric than acceptance rate.", "Mario Rodriguez", "CPO, GitHub"),
        ("The human role becomes designing the factory and the constraints and the outcomes and the verification loop.", "Sesh Malah", "VP Engineering, Datadog"),
        ("Design for the next version of Cloud, not just the current one.", "Dianne Penn", "Head of Product for Research"),
        ("Give it a target, a way to improve, and a way to measure. It'll just keep going until it's done.", "Boris Cherny", "Head of Claude Code"),
    ]

    items = ""
    colors = ["--accent-primary", "--accent-secondary", "--accent-tertiary", "--accent-highlight", "--accent-purple"]
    for i, (text, speaker, role) in enumerate(top_quotes):
        color = colors[i % len(colors)]
        items += f"""
        <div class="quote-block" style="border-left-color: var({color});">
            <div class="quote-text">{html.escape(text)}</div>
            <div class="quote-attribution" style="color: var({color});">-- {html.escape(speaker)}, {html.escape(role)}</div>
        </div>
        """

    return items


def _generate_timeline_svg(sessions: list) -> str:
    """Generate an SVG timeline of sessions."""
    colors = ["#c45d3e", "#3d6b5e", "#5b7fa5", "#d4a853", "#8b5e83",
              "#c45d3e", "#3d6b5e", "#5b7fa5", "#d4a853"]
    height = len(sessions) * 100 + 40
    items = ""
    for i, s in enumerate(sessions):
        y = i * 100 + 40
        c = colors[i % len(colors)]
        speakers = ", ".join(sp["name"] for sp in s["speakers"])
        items += f"""
        <g>
            <circle cx="30" cy="{y}" r="12" fill="{c}" />
            <text x="30" y="{y + 5}" text-anchor="middle" fill="white" font-size="11" font-weight="bold">{i+1}</text>
            <line x1="30" y1="{y + 12}" x2="30" y2="{y + 88}" stroke="{c}" stroke-width="2" stroke-dasharray="4,4" opacity="0.4"/>
            <text x="56" y="{y - 8}" font-size="13" font-weight="700" fill="#2d2d2d">{html.escape(s['title'])}</text>
            <text x="56" y="{y + 10}" font-size="11" fill="#5a5a5a">{html.escape(speakers)}</text>
            <text x="56" y="{y + 28}" font-size="10" fill="#8a8a8a">{s['duration']}</text>
        </g>
        """
    return f"""
    <svg width="100%" viewBox="0 0 700 {height}" xmlns="http://www.w3.org/2000/svg"
         style="background:var(--bg-card); border-radius:var(--radius-md); border:1px solid var(--border-light); padding:1rem;">
        <style>text {{ font-family: Inter, sans-serif; }}</style>
        {items}
    </svg>
    """


def generate_session_html(session: dict, session_index: int) -> str:
    """Generate a detailed HTML page for a single session."""
    speakers_html = ""
    speaker_colors = ["--accent-primary", "--accent-secondary", "--accent-tertiary", "--accent-highlight", "--accent-purple"]
    for si, sp in enumerate(session["speakers"]):
        sc = speaker_colors[si % len(speaker_colors)]
        speakers_html += f"""
        <div style="display:flex; align-items:center; gap:0.75rem; padding:0.75rem 0;">
            <div style="width:44px; height:44px; border-radius:50%; background:var({sc});
                        display:flex; align-items:center; justify-content:center; color:white;
                        font-weight:700; font-size:1rem;">{html.escape(sp['name'][0])}</div>
            <div>
                <div style="font-weight:600;">{html.escape(sp['name'])}</div>
                <div style="font-size:0.85rem; color:var(--text-secondary);">{html.escape(sp['role'])}</div>
            </div>
        </div>
        """

    # Actual speakers note (if content differs from video title)
    actual_speakers_note = ""
    if "actual_speakers" in session:
        actual_speakers_note = f"""
        <div class="actual-speakers-note">
            <strong>Note on session content:</strong> {html.escape(session['actual_speakers']['note'])}
        </div>
        """

    key_points_html = "\n".join(
        f'<li>{html.escape(kp)}</li>' for kp in session["key_points"]
    )

    themes_html = "".join(
        f'<span class="badge badge-{"green" if i % 4 == 0 else "blue" if i % 4 == 1 else "gold" if i % 4 == 2 else "purple"}">{html.escape(t)}</span>'
        for i, t in enumerate(session["themes"])
    )

    # Generate quotes section
    quotes_html = ""
    if "quotes" in session and session["quotes"]:
        quote_items = ""
        q_colors = ["--accent-primary", "--accent-secondary", "--accent-tertiary", "--accent-highlight", "--accent-purple"]
        for qi, q in enumerate(session["quotes"]):
            qc = q_colors[qi % len(q_colors)]
            quote_items += f"""
            <div class="quote-block" style="border-left-color: var({qc});">
                <div class="quote-text">{html.escape(q['text'])}</div>
                <div class="quote-attribution" style="color: var({qc});">-- {html.escape(q['speaker'])}</div>
            </div>
            """
        quotes_html = f"""
        <section style="margin:2.5rem 0;">
            <h2 style="margin-bottom:1rem;">Notable Quotes</h2>
            {quote_items}
        </section>
        """

    # Generate transcript highlights section
    highlights_html = ""
    if "transcript_highlights" in session and session["transcript_highlights"]:
        highlight_items = "\n".join(
            f'<li>{html.escape(line)}</li>' for line in session["transcript_highlights"]
        )
        highlights_html = f"""
        <details style="margin-top:2rem;">
            <summary>Transcript Highlights ({len(session['transcript_highlights'])} key moments)</summary>
            <div>
                <p style="color:var(--text-tertiary); font-size:0.85rem; margin-bottom:1rem;">
                    Curated excerpts from the session transcript, capturing key moments and insights.
                </p>
                <ul class="transcript-lines">
                    {highlight_items}
                </ul>
            </div>
        </details>
        """

    # Generate session summary with paragraph breaks
    details_paragraphs = ""
    for para in session["details"].split("\n\n"):
        para = para.strip()
        if para:
            details_paragraphs += f"<p>{html.escape(para)}</p>\n"

    # Generate a simple SVG diagram for the session
    diagram_svg = _generate_session_diagram(session)

    # Navigation
    sessions = CONFERENCE_DATA["sessions"]
    prev_link = ""
    next_link = ""
    if session_index > 0:
        prev_s = sessions[session_index - 1]
        prev_link = f'<a href="{prev_s["id"]}.html" style="color:var(--text-secondary);">&larr; {html.escape(prev_s["title"])}</a>'
    if session_index < len(sessions) - 1:
        next_s = sessions[session_index + 1]
        next_link = f'<a href="{next_s["id"]}.html" style="color:var(--text-secondary);">{html.escape(next_s["title"])} &rarr;</a>'

    # Check for raw transcript
    transcript_section = ""
    transcript_file = TRANSCRIPT_DIR / f"{session['id']}.txt"
    if transcript_file.exists():
        with open(transcript_file) as f:
            lines = f.readlines()
        # Take first 50 lines as a preview (skip header lines)
        preview_text = "".join(lines[4:54])
        transcript_section = f"""
        <details style="margin-top:1rem;">
            <summary>Raw Transcript Preview (Whisper)</summary>
            <div>
                <p style="color:var(--text-tertiary); font-size:0.85rem; margin-bottom:0.75rem;">
                    Raw Whisper transcription. May contain errors -- see curated highlights above for verified content.
                </p>
                <pre style="background:var(--bg-code); color:var(--text-inverse); padding:1.5rem;
                            border-radius:var(--radius-sm); overflow-x:auto; font-size:0.8rem;
                            line-height:1.6; font-family:var(--font-mono); max-height:400px; overflow-y:auto;">{html.escape(preview_text)}</pre>
                <p style="color:var(--text-tertiary); font-size:0.85rem; margin-top:0.5rem;">
                    Full transcript available in <code>transcripts/{session['id']}.txt</code>
                </p>
            </div>
        </details>
        """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{html.escape(session['title'])} -- Code with Claude 2026</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>{DESIGN_SYSTEM_CSS}</style>
</head>
<body>
    <div class="wrap">
        <!-- Navigation -->
        <div style="display:flex; justify-content:space-between; padding:1rem 0; border-bottom:1px solid var(--border-light); font-size:0.9rem;">
            <div>{prev_link}</div>
            <a href="index.html" style="font-weight:600;">All Sessions</a>
            <div>{next_link}</div>
        </div>

        <!-- Hero -->
        <div class="hero">
            <div style="display:flex; gap:0.75rem; align-items:center; margin-bottom:1rem; flex-wrap:wrap;">
                <span class="badge badge-accent">Session {session_index + 1}</span>
                <span class="badge badge-outline">{session['duration']}</span>
            </div>
            <h1>{html.escape(session['title'])}</h1>
            <div class="tag-row" style="margin-top:1rem;">{themes_html}</div>
        </div>

        {actual_speakers_note}

        <!-- Speakers -->
        <section style="margin:2rem 0;">
            <h2 style="margin-bottom:0.5rem;">Speakers</h2>
            {speakers_html}
        </section>

        <!-- Notable Quotes -->
        {quotes_html}

        <!-- Key Points -->
        <section style="margin:2rem 0;">
            <h2 style="margin-bottom:1rem;">Key Points</h2>
            <ul class="kp-list">
                {key_points_html}
            </ul>
        </section>

        <!-- Diagram -->
        <section style="margin:2rem 0;">
            <h2 style="margin-bottom:1rem;">Concept Map</h2>
            {diagram_svg}
        </section>

        <!-- Session Summary -->
        <section style="margin:2.5rem 0;">
            <h2 style="margin-bottom:1rem;">Session Summary</h2>
            <div class="card session-summary" style="line-height:1.85; padding:clamp(1.5rem, 4vw, 2.5rem);">
                {details_paragraphs}
            </div>
        </section>

        <!-- Video -->
        <section style="margin:2rem 0;">
            <h2 style="margin-bottom:1rem;">Watch</h2>
            <div style="position:relative; padding-bottom:56.25%; height:0; overflow:hidden; border-radius:var(--radius-md); box-shadow:var(--shadow-md);">
                <iframe src="https://www.youtube.com/embed/{session['video_id']}"
                        style="position:absolute; top:0; left:0; width:100%; height:100%; border:none;"
                        allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                        allowfullscreen></iframe>
            </div>
        </section>

        <!-- Transcript Highlights (collapsible) -->
        {highlights_html}

        <!-- Raw Transcript (collapsible) -->
        {transcript_section}

        <!-- Navigation -->
        <div style="display:flex; justify-content:space-between; padding:2rem 0; border-top:1px solid var(--border-light); font-size:0.9rem; margin-top:2rem;">
            <div>{prev_link}</div>
            <a href="index.html" style="font-weight:600;">All Sessions</a>
            <div>{next_link}</div>
        </div>

        <div class="footer">
            <p>Code with Claude SF 2026 -- Session Summary</p>
            <p style="margin-top:0.25rem; font-size:0.8rem;">Content verified against Whisper transcripts</p>
        </div>
    </div>
</body>
</html>"""


def _generate_session_diagram(session: dict) -> str:
    """Generate a concept-map SVG for a session's key points."""
    kps = session["key_points"]
    title = session["title"]

    # Center node
    cx, cy = 350, 200
    n = len(kps)

    nodes = ""
    lines = ""

    # Use fewer points if there are many key points (max 8 in diagram)
    display_kps = kps[:8]
    n = len(display_kps)

    for i, kp in enumerate(display_kps):
        angle = (2 * math.pi * i / n) - math.pi / 2
        r = 155
        nx = cx + r * math.cos(angle)
        ny = cy + r * math.sin(angle)

        # Truncate long text
        display = kp[:42] + ("..." if len(kp) > 42 else "")

        lines += f'<line x1="{cx}" y1="{cy}" x2="{nx}" y2="{ny}" stroke="#e0dcd4" stroke-width="1.5"/>'

        # Text background
        tw = len(display) * 5.2 + 24
        nodes += f"""
        <g>
            <rect x="{nx - tw/2}" y="{ny - 14}" width="{tw}" height="28" rx="14"
                  fill="white" stroke="#e0dcd4" stroke-width="1"/>
            <text x="{nx}" y="{ny + 4}" text-anchor="middle" font-size="9.5" fill="#2d2d2d">{html.escape(display)}</text>
        </g>
        """

    # Center node
    center = f"""
    <circle cx="{cx}" cy="{cy}" r="50" fill="#c45d3e" />
    <text x="{cx}" y="{cy - 5}" text-anchor="middle" fill="white" font-size="11" font-weight="700">
        Session {session_index_for(session) + 1}
    </text>
    <text x="{cx}" y="{cy + 12}" text-anchor="middle" fill="rgba(255,255,255,0.8)" font-size="9">Key Points</text>
    """

    return f"""
    <svg width="100%" viewBox="0 0 700 400" xmlns="http://www.w3.org/2000/svg"
         style="background:var(--bg-card); border-radius:var(--radius-md); border:1px solid var(--border-light);">
        <style>text {{ font-family: Inter, sans-serif; }}</style>
        {lines}
        {nodes}
        {center}
    </svg>
    """


def session_index_for(session: dict) -> int:
    """Get the index of a session in the conference data."""
    for i, s in enumerate(CONFERENCE_DATA["sessions"]):
        if s["id"] == session["id"]:
            return i
    return 0


def main():
    parser = argparse.ArgumentParser(description="Generate HTML summaries")
    parser.add_argument("--from-transcripts", action="store_true",
                        help="Include transcript data if available")
    args = parser.parse_args()

    HTML_DIR.mkdir(parents=True, exist_ok=True)

    print("Generating HTML summary pages...")
    print(f"Output directory: {HTML_DIR}\n")

    # Generate index page
    index_path = HTML_DIR / "index.html"
    with open(index_path, "w") as f:
        f.write(generate_index_html())
    print(f"  Created: index.html")

    # Generate individual session pages
    sessions = CONFERENCE_DATA["sessions"]
    for i, session in enumerate(sessions):
        filename = f"{session['id']}.html"
        filepath = HTML_DIR / filename
        with open(filepath, "w") as f:
            f.write(generate_session_html(session, i))
        print(f"  Created: {filename}")

    print(f"\n{'=' * 60}")
    print(f"Generated {len(sessions) + 1} HTML files in {HTML_DIR}")
    print(f"\nOpen in browser:")
    print(f"  open {HTML_DIR / 'index.html'}")


if __name__ == "__main__":
    main()
