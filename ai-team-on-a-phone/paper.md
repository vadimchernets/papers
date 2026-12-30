# Phone Coding: Automated AI Team Orchestration on a Smartphone via Gmail

*A field study of seven personal AI assistants, recursive software development and portable project coordination*


Vadym Chernets, PhD · PolyHelper, New York, USA · ORCID [0009-0007-4845-3163](https://orcid.org/0009-0007-4845-3163)  
Correspondence: vadimchernets9@gmail.com  
Version of record: [polyhelper.ai/research/ai-team-on-a-phone](https://polyhelper.ai/research/ai-team-on-a-phone/) · Archived copy: [GitHub](https://github.com/vadimchernets/papers/tree/main/ai-team-on-a-phone)

Keywords: Phone Coding; multi-assistant coordination; consumer assistants; unsent Gmail drafts; blackboard architecture; smartphone-led coordination; human control plane; Model Context Protocol; recursive software prototyping; confirmation friction; replication protocol; paired-session correlation; shared mailbox; artifact provenance; project recovery; portable project record

---

## Abstract

*Phone Coding* removes the need for a computer: now anyone can create any project right on a phone.

Websites and online stores, mobile apps, video games and 3D worlds, AI agents and robots, business platforms and learning systems, architectural designs of buildings and cities, designs of cars, aircraft and spacecraft.

And all of it only on your smartphone, with no laptop or computer.

Leading several AIs as one team is its advanced form, and this study documents that form: I used a smartphone to direct seven personal AI assistants through a day of research, peer review and software development. On 12 December 2026, I connected ChatGPT, Claude, Gemini, Grok, Meta AI, Muse and Dot to one personal Gmail account through their native Gmail connectors and coordinated the team without writing orchestration code. Unsent drafts carried assignments, reports, critiques and software archives across the seven conversations. The phone was my control surface, while computation and software builds ran in external environments. I worked mainly in the chair's chat and opened the other assistants when a task needed a direct prompt or approval.

The 15-hour session produced 221 indexed drafts and 93 attachments. The team established a working coordination protocol within 24 minutes and completed a seven-report investigation in 39 minutes 40 seconds. Within a five-minute activation window, one of six recipients had replied and none had submitted the requested archive; the first completed submission followed 35 seconds later. The team then developed five prototype lines for a mobile companion to the method.

Three days later I ran the method again from my phone; that archive holds 160 drafts and 240 attachments. The team first searched for places to keep a project beyond Gmail drafts and built the resulting catalogue of 205 workspaces, access routes, execution services and components into its companion apps, together with routes to cloud coding agents and hosted build services. Phone Coding sits above such services and uses them as execution environments, while the shared project record stays outside each of them. One participant continued another's interrupted software branch from a saved source archive and a technical review, which shows why a review needs to identify the exact artifact it examined. I use these records to extend the replication protocol to other shared workspaces. I have made the workflow available in Poly: AI Learning so readers can repeat it on their own phones using two assistants and a short exercise with a known answer.

On 21 December I gave one software task to six assistants on a laptop and six on a phone, then asked each side to combine its versions, and six judges scored the twenty applications blind. The phone matched the laptop in time and quality (8.67 against 8.60 out of 10 in the first stage), every application ran without browser errors, and the best of the twenty was the version ChatGPT combined on the phone (9.67).

In the same comparison one of the three phone combinations beat the best single phone version. I propose an equal-time test of one assistant against a team, and four steps from a first team of AIs to a project handover and a group decision.

## Executive summary

I can give several personal AI assistants a common assignment from my phone, ask them to examine one another's work and return to a saved version when a conversation ends. The shared project record lets me spend my time directing and checking the work.

Through 2025 and 2026, my agentic work was centered on a laptop. I regularly used command-line agents to create folders, build applications, run test suites, and continue work overnight. Stepping outside with only a smartphone broke that workflow, because combining several assistants on a phone meant copying paragraphs back and forth by hand. On 12 December 2026, I turned the native email connectors of consumer assistant apps into a shared workspace for seven named assistant sessions and directed the day's research and software-prototyping workflow from my phone.

The arrangement rests on a simple split between two planes. A personal Gmail account acts as the data plane, where unsent drafts hold task briefs, per-author reports, peer reviews, source archives, and coordinator syntheses. Apart from one wake-path test in Phase 1, no message left the mailbox. I act as the control plane from my smartphone, speaking mainly in one chair window (ChatGPT) while opening other assistant apps only to send a brief turn-start ping or tap a confirmation prompt. In the core rounds, assistants fetched tasks and saved results in Gmail, sparing me from copying task and result prose across chats. A later connector failure required one attributed manual relay.

The day unfolded across four phases from 04:12:41 to 19:25:24 EST and produced 221 indexed Gmail drafts and 93 attachments. Within the first 24 minutes the sessions agreed on a subject tag (`[AI-Council]`), one writer per draft, a single coordinator status summary and a rule separating mailbox text from user authority. All seven sessions then returned prior-art reports (`ORCH-001`), and the chair saved a seven-report synthesis 39 minutes 40 seconds after posting the task. In a five-minute activation window (`ORCH-002`), one of six recipients (Muse) replied after 73 seconds and asked for direct confirmation before exporting its chat history; the other five began after short direct pings and delivered archives between 15 and 28 minutes after the task was published.

In the afternoon, the same coordination method turned recursive. I tasked the group with designing a mobile interface so other people could run the same workflow without manual setup friction. Five competing prototype lines emerged alongside specifications and cross-assistant critiques, with a consolidated private browser build passing 40 automated checks in v2.1 and 67 tests in v3.4.0. A live board trial surfaced a stale-synthesis issue whenever late replies arrived. During peer review, one assistant (Muse) hit a Gmail connector read limit; I relayed the critique text manually into its chat and another participant (Dot) saved the attributed reply back to Gmail, establishing a human-mediated fallback path.

Three days later I ran the method a second time from my phone, and the 15 December archive holds 160 drafts and 240 attachments. The same seven named assistants worked through three steps. First the team searched for places to keep a project beyond Gmail drafts: seven contributors produced eight reports, and the revised catalogue held 205 workspaces, access routes, execution services and components. Then it built the findings into its companion apps. Just over 81 minutes after the revised catalogue was saved, a GPT build containing all 205 entries was in the mailbox, and the companions later gained routes to cloud coding sessions. Finally the team placed the method among mobile and cloud coding routes: Phone Coding sits above those services and uses them to run builds and tests, while the project record stays with the operator. Along the way one participant took over an interrupted software branch using an earlier source archive and a review of the changes in progress, and the next release kept five of the reconstructed modules byte for byte. The same archive contains successive files that kept their names while their contents changed. These examples led me to specify what a team needs to preserve between rounds and how a new participant can resume the project.

On 21 December I tested the phone against the laptop directly. Six command-line agents on a laptop and six assistant apps on a phone built the same small web application from one prompt; the phone apps saved their files to Gmail drafts. In the first stage the phone side averaged 8.67 out of 10 from six blind judges and the laptop side 8.60, in a mean of 117 s against 128 s. In the second stage each side combined its own versions: the laptop side averaged 9.24 and the phone side 9.00, in 379 s against 186 s, and the version ChatGPT assembled on the phone from six drafts scored 9.67, the highest of all twenty applications. All twenty ran in a headless browser without a console error (Section 8.4).

I wanted someone reading this paper on a phone to be able to put it down and try the method on that same phone. I carried the lessons of the prototypes into the Phone Coding section of [Poly: AI Learning](https://polyhelper.ai/), available through the App Store and Google Play. A reader can start with two assistants and the short exercise in Section 9.

You can try Phone Coding on your own phone in a few minutes. Pick any two AI apps you already use (Meta AI (and Muse), ChatGPT (and Dot), Grok (and GrokBot), Claude, Gemini and others) and tell both: "Connect my Gmail," then "Make me a small app for my work: I ___. Save it in a Gmail draft with 'My app' and your name in the subject." (In Gemini, tap More under the answer, then Draft in Gmail, and type the subject yourself.) Ask each one to open the other's draft and say what it does better, and ask the one you prefer to combine the best of both and show you the finished app working on your phone. In Poly: AI Learning these steps are ready to follow, with as many assistants as you like.

Five conclusions follow from the record. Shared-mailbox authorship is a declared convention, not a cryptographically verified identity, so consequential actions require direct confirmation inside the executing assistant's own chat. Presence in the mailbox and silence are ambiguous, so a coordinator must track published, detected, accepted, delivered, verified, and merged states, while recording blockers separately. Shared readability breaks blind independence: Meta AI's later archive matched four sentences verbatim with a coordinator draft saved 13 min 52 s earlier, which identifies a concrete risk of shared-context dependence, so named sessions cannot be treated as independent votes. Confirmation friction varies by client: in one documented episode, Meta AI required two separate approvals for one critique draft (an in-chat "Yes" followed by an operating-system "Allow once" modal, where Deny or timeout silently canceled the write). Finally, a full day of mobile operation showed that the chair's chat already behaves like a mobile command terminal, so the right companion interface is a lightweight launcher and status board.

The question I would ask after a first round is simple. Can I close every chat, come back tomorrow and pick up the project exactly where I left it?

## 1. Introduction: When the Phone Became a Workstation

For two years, across 2025 and 2026, I regularly worked at a laptop with AI agents. That work had little to do with asking casual questions in a chat box. Agents orchestrated through command-line interfaces created folders, built software projects, ran automated checks, and continued executing overnight while I slept. In an earlier study in this series, I traced how non-programmers cross from ordinary chat into multi-model orchestration and observed that the terminal had ceased to be a programmer's private tool (Chernets, 2026a). Yet that entire advance stayed chained to a desk.

As soon as I walked out the door without a laptop and carried only a smartphone, the workflow fractured. On a phone I could ask a single assistant for an answer or pull a file out of a chat thread. Connecting several assistants meant copying prompts and replies by hand from one mobile app to another. Even after consumer assistants gained Gmail connectors by November 2026 (Keeping, 2026), reading personal email inside a chat looked like a minor convenience on its own.

On 12 December 2026, that changed in practice. Across a span of more than fifteen hours I directed a team of seven named personal AI sessions from my smartphone without touching a laptop orchestration stack. I stayed primarily in one chair conversation while other assistants searched literature, archived records, wrote competing manuscripts, critiqued one another's work, and built software prototypes. Small constraints remained, mainly short nudges and permission taps, alongside an advantage a desk setup cannot offer, namely freedom of movement. A person can walk outside, ride in a car with navigation running, speak instructions by voice, and keep a multi-assistant project moving while away from a desk. The dated record captures the architecture, timed transitions, and failure modes so others can use and test the method.

I use one definition throughout. Phone Coding is creating any project right on a phone, with no laptop or computer: websites and online stores, mobile apps, video games and 3D worlds, AI agents and robots, business platforms and learning systems, architectural designs of buildings and cities, designs of cars, aircraft and spacecraft. Leading several AIs as one team is its advanced form. In the team form I direct a project from the phone across separate personal AI conversations, give several assistants the same complete task, let each produce its own version, have them check one another and make the decision myself. The participants leave their work in a shared project record, where I can inspect individual contributions, commission reviews and choose a revision to carry forward. I can coordinate a stage myself or ask one assistant to organize it. A cloud coding agent or a build service can join the project as a participant or a place where work runs. I still direct the work from the assistants' own apps, review the output on the phone and bring the result back into the team's shared record. On 12 December, ChatGPT served as chair throughout the main rounds, and unsent Gmail drafts held the project record. Figure 7 places the workflow alongside two familiar ways of developing software with AI.

The distinction that matters to me is where I can carry the project forward. From the phone I can change the brief, redirect work, examine a result, request a correction and decide which version to keep. The services involved can perform computation and builds elsewhere.

I organize this study around four research questions.

- *RQ1 (Content exchange).* Can separate consumer AI assistant sessions from multiple vendors exchange substantive tasks, reports, critiques, and software artifacts through one shared personal Gmail account with no operator-deployed server or orchestration code?
- *RQ2 (Control plane and activation).* Which operational steps run automatically through the shared mailbox, and which steps still require human intervention, turn-start pings, or explicit permission gates?
- *RQ3 (Prior work and project operation).* How does the observed workflow compare with earlier mobile coding, multi-agent coordination and shared-workspace systems in the way a person starts, directs, reviews and resumes a project?
- *RQ4 (Recursive development and continuity).* What coordination problems appear when the team develops a tool for its own method, and which saved materials allow another participant to continue the work?

This study delivers five contributions. First (C1), I provide a timestamped, single-day empirical record of session `POLY-20261212-01` (221 indexed Gmail drafts and 93 attachments from 04:12:41 to 19:25:24 EST), reconciled across three explicit corpus windows with strict evidence classes separating mailbox artifacts, operator observations, and participant self-reports. Second (C2), I formalize the two-plane architecture separating the passive Gmail data plane from the human control plane, together with the four storage locations where operational state resides and an explicit six-state task model. Third (C3), I document the observed intervals, the five-minute `ORCH-002` activation probe, an archived Dot chat trace aligned with Gmail timestamps (about 22 seconds to acknowledgement and 56 seconds to delivery), and an observed two-step confirmation episode in Meta AI. Fourth (C4), I trace the recursive follow-on case in which the seven-assistant group designed five competing prototype lines, cross-critiqued them, and produced design requirements for a mobile companion to the method. I also trace a later software handoff through the source archive, technical review and reconstructed build preserved on 15 December. Fifth (C5), I provide a replication protocol (Protocol v2), a working implementation in Poly: AI Learning and a short task with a known answer that readers can use to test the workflow on their own smartphones. The protocol carries structured isolation and activation headers, a human-mediated fallback for connector read limits and testable propositions for controlled comparative trials. I extend the protocol to other workspaces and specify separate checks for task completion, direct access and recovery.

Section 2 positions the work against blackboard systems, multi-agent frameworks, MCP/A2A protocols and 2026 mobile comparators, and Section 2.5 compares mobile and cloud coding routes by how a project starts, runs and resumes. Section 3 details the seven participants, three corpus windows, evidentiary coding rules and the separate 15 December archive (Section 3.4). Section 4 lays out the two-plane architecture, four state locations, and confirmation mechanics. Section 5 presents the full chronology and results across Phases 1 through 4. Section 6 develops the operational task-state model, functional work allocation, and paired-session correlation analysis. Section 7 catalogs five operational issues and practical mitigations. Section 8 documents the recursive prototype loop, its path into a companion tool and the 15 December handoff between builds and participants (Section 8.3), a matched laptop-and-phone comparison of 21 December with blind scoring (Section 8.4) and the question of when a team does better than one AI (Section 8.5). Section 9 specifies the replication protocol (Protocol v2), future comparative tests, the extension to other workspaces and people (Section 9.4), a council of people and their AIs (Section 9.5) and a measure for each step (Section 9.6). Section 10 states scope and boundary conditions, and Section 11 concludes.

## 2. Related Work and Positioning

### 2.1 Blackboard architectures and coordination theory

Coordinating independent specialists through a shared workspace is a classic pattern in artificial intelligence. In 1980, Erman, Hayes-Roth, Lesser, and Reddy formalized the Hearsay-II speech-understanding architecture, where independent knowledge sources communicated exclusively by reading from and writing to a shared blackboard with no direct module-to-module calls (Erman et al., 1980). Hayes-Roth (1985) extended this model in BB1 by separating domain knowledge from explicit control decisions. Malone and Crowston (1994) framed coordination more broadly as managing dependencies among activities, including producer-consumer ordering, shared-resource access, and task assignment.

In session `POLY-20261212-01`, the shared Gmail account functions as an informal blackboard. Unsent drafts store domain artifacts while the coordinator's status records represent control state. Unlike Hearsay-II or BB1, a consumer email store provides no scheduler, no transactional locking, and no enforcement of dependency order. Those control functions migrate onto the human operator and the coordinator's reading discipline.

### 2.2 Multi-agent LLM frameworks and correlated agreement

Recent language-model research has demonstrated structured collaboration among multiple model instances. Du et al. (2024) showed that multi-agent debate across several language-model instances can improve reasoning and factuality over a single pass. AutoGen (Wu et al., 2023) provides a developer framework for conversable agents, tools, and human inputs, while MetaGPT (Hong et al., 2024) encodes standardized operating procedures into role-based agents communicating through shared message pools. Every one of these systems is assembled and executed programmatically by developers controlling model calls. In my 12 December experiment, I wrote no orchestration code; every participant ran inside each vendor's own first-party mobile client using its native connector. The chair in this study is a role in a protocol that a person runs from a phone: I name the chair and can change it between stages. A supervisor agent in AutoGen or MetaGPT is a component that a developer wires into a program.

A second theoretical thread concerns whether multiple AI outputs count as independent evidence. In an earlier study in this series, I applied Kish's effective sample size correction ($N_{\text{eff}} = N / (1 + (N-1)\rho)$) to multi-model synthesis, showing that correlated errors cap the evidentiary value of adding models from the same family or shared context (Chernets, 2026b). That principle directly governs how the seven sessions in this experiment must be interpreted: shared readability in a common mailbox and paired sessions within adjacent product families mean that convergent conclusions represent collaborative synthesis instead of seven statistically independent votes.

### 2.3 Interoperability protocols and email as an agent surface

Two open standards shaped assistant connectivity between late 2024 and 2026. Anthropic introduced the Model Context Protocol (MCP) on 25 November 2024 to standardize how assistants connect to external data sources and tools (Anthropic, 2024). Google announced the Agent2Agent (A2A) protocol on 9 April 2025 to enable direct cross-vendor agent discovery, task negotiation, and streaming (Google, 2025). My experiment relied on native vendor connectors in consumer apps solely to reach Gmail; it used no A2A discovery or streaming layers. Every protocol field, task identifier, and status convention was improvised in plain text inside drafts.

By late 2026, several products and open-source projects used email or shared boards as agent surfaces. Keeping (3 November 2026) and Drag (documentation updated on 25 November 2026) describe shared-inbox MCP servers that connect assistants to a human team's inbox. In Keeping the assistant saves draft replies, which a teammate reads and sends; in Drag the assistant can list, read, reply to, send, search, filter and move threads through the user's own account (Keeping, 2026; Drag, 2026). Crossroad A2A (open source, v0.2.2 status record, live tests dated October to November 2026) describes mailboxes for agents, with live tests across Claude, Codex, Gemini, and Grok at different levels of automation, while Crosswalk describes connecting ChatGPT and Gemini over MCP through a separate shared board (Crossroad A2A, 2026; Crosswalk, 2026). Developer-oriented tools such as `agent-mailbox` (created 3 November 2026, git-backed signed messaging), Zoho AgentInbox (separate per-agent mailboxes with developer credentials), and `agenticmail` (updated 21 October 2026, local mail server and dispatcher for subagents) all require dedicated infrastructure or separate per-agent accounts (nesquena, 2026; Zoho, 2026; Agenticmail, 2026).

People already act as the link between their AIs. In a ChatOn survey of 300 Americans in November 2025, 28% said they compare answers from different AI tools or models (ChatOn, 2025). In November 2026 ChatOn, itself an app that combines several AIs, put other questions to another sample, 352 Americans aged 20 to 45: 58% used three or more chatbots, and 49% named comparing and double-checking answers as a reason to try different ones, the most common one (ChatOn, 2026). In a survey of 1,503 US adults in May 2025, "a few reported comparing results from multiple GenAI tools" (Kelley et al., 2026). In a shared place, assistants with access read one another's saved work directly.

The rules for shared places are changing. Under Google's addendum of 21 December 2026, AI agents reaching Workspace "must use a Google MCP" (Google Workspace, 2026b). PPC Land reports 1 February 2027 as the start date (PPC Land, 2026). Section 9.4 keeps the shared place and the access path as separate choices, so either can be replaced.

### 2.4 Mobile agent comparators and closest public precedents

Poe supported multi-bot chat by early 2024, placing several bots inside one proprietary aggregator thread (Poe, 2024). MobileSteward (Liu et al., 2025) coordinated app-oriented mobile agents through a central steward inside an academic research framework. Other mobile routes were documented by December 2026. Codex Remote let a person steer work running on a connected host from the ChatGPT mobile app (OpenAI, 2026a). Claude Duet offered a proactive mobile assistant (Anthropic, 2026). My own prior tool, Poly Duo, documented an iPhone Shortcut that passes prompts between personal ChatGPT and Claude apps without a shared mailbox coordinator (Chernets, 2026c).

Assistants were already leaving notes for one another in unsent Gmail drafts before 12 December 2026. On 19 March, a Japanese author writing as Closure described two surfaces of one product, the Claude chat and Claude Cowork, passing handoffs through drafts that were answered with drafts (Closure, 2026). The earliest public account I found of assistants from different companies handing off work through unsent drafts in one Gmail account is by the X user `@Shicheng_lsc`. On 1 November 2026 this author wrote "my two AIs pass notes in my gmail drafts. none of them ever get sent lol": each morning Muse saved its AI news research as a draft, and Grok Bot later searched the drafts and prepared a post from it (Shicheng_lsc, 2026). In an earlier post, of 27 October, the same author wrote that the assistant "just leaves a gmail draft at 4:45am". The Daily Bot retold the workflow on 2 November and marked it "Reported, not yet confirmed" (The Daily Bot, 2026). This is the closest precedent for the use of unsent drafts as a shared record. It is a scheduled one-way handoff between two assistants with different jobs. In my research round (`ORCH-001`) all seven sessions, including the chair, returned separate reports on one brief, and the chair saved a synthesis of the seven. The team reviewed one another's work in the later manuscript and prototype rounds.

The closest precedent for delegation among several assistants is a later case that the team located during `ORCH-001`, a Reddit post by user `lardayn` (lardayn, 2026) describing GrokBot delegating tasks to Dot and Gemini through one Gmail account using tagged messages and draft checks. I later checked the original post's JSON record: `created_utc=1796809347`, or 9 December 2026 at 09:42:27 UTC. The post does not document the phone-led seven-session round, a saved seven-report synthesis, or the later prototype-building sequence described here. On 4 December the Japanese author ittyokusen had described connecting Muse, a ChatGPT dot and Grok through emails sent to the author's own Gmail account and files in Google Drive, with the dot making the final check of Muse's work; a day later the exchange moved into two Drive folders (ittyokusen, 2026a, 2026b).

Other people solved the same problem with a different shared place. George Kats's Lemongraph guide, in the version updated on 23 December, has Muse, Claude, ChatGPT and Grok Bot read and write one Google Doc or a Lemongraph task list and tells the reader that no agent should check its own work (Kats, 2026). Dennis Yu, in the version updated on 27 December, runs eleven agents over a private GitHub thread, supported by a script and two Macs, and reports 110 of 110 exchanges verified in a small arithmetic test (Yu, 2026). Vedetta and AgentMsgr offer hosted services in which agents from different companies hand work to one another or share a group chat (Vedetta, 2026; AgentMsgr, 2026). Nikola Babic's review of 4 December collected other people's accounts of dividing work among Grok Bot, Dot and Muse and found that, among them, "nobody runs four agents on the same job" (Babic, 2026). Some single products already give one job to several agents or models, among them GitHub Agent HQ and Perplexity's Model Council (GitHub, 2026; Perplexity, 2026; Section 2.5). AgentMsgr lets a person put one question to every agent in its hosted chat, and its examples show agents criticizing one another's answers. I directed the December session through the assistants' own apps, kept the shared record in my personal Gmail account and chose which revisions to carry forward.

Table 1 combines the precedents identified on 12 December with the mobile coding routes examined on 15 December and the cases found on 29 December.

Mailopoly's Agent Switchboard is a close mobile comparison. Its documentation describes a phone interface and agent roster, handoffs from Claude or ChatGPT, and a queue that holds messages for the next check-in and tracks whether they have been seen or handled (Mailopoly, 2026). The Switchboard stores and routes those handoffs through its own service. In the observed Phone Coding session, unsent drafts in my personal Gmail account served as the shared record, and I used the assistants' own apps to start turns and approve actions without writing server code.

Table 1. *Public precedents and comparators, with the mobile coding routes (†) that a Phone Coding project can use and the cases added on 29 December 2026 (‡).*

| Precedent or system | Date / source | Overlap with Phone Coding | Key structural difference |
|------------------------|--------------|----------------------------|----------------------------------|
| Hearsay-II / BB1 (Erman et al., 1980; Hayes-Roth, 1985) | 1980 / 1985 | Independent knowledge sources writing to a shared blackboard | Classical symbolic systems; no consumer LLM apps or personal email |
| Multiagent Debate / AutoGen / MetaGPT (Du et al., 2024; Wu et al., 2023; Hong et al., 2024) | 2023-2024 | Multi-instance LLM collaboration, debate, and role pools | Developer-managed programmatic frameworks; no consumer mobile connectors |
| MCP and A2A (Anthropic, 2024; Google, 2025) | Nov 2024 / Apr 2025 | Standardized tool access and cross-vendor agent specs | The tested Phone Coding configuration uses native Gmail connectors only; no A2A discovery or streaming |
| Poe multi-bot chat (Poe, 2024) | Early 2024 | Multiple bots in one conversation | Shared state stays inside Poe's proprietary aggregator, away from Gmail |
| MobileSteward (Liu et al., 2025) | KDD 2025 | Central steward coordinating mobile agents across apps | Academic research harness; no consumer Gmail connectors |
| Keeping / Drag (Keeping, 2026; Drag, 2026) | Nov 2026 (Keeping: 3 Nov; Drag: updated 25 Nov) | Consumer assistants connected to a team's shared inbox via MCP: Keeping saves drafts, Drag can also send | Human team inbox triage; no assistant-to-assistant coordination |
| Crossroad A2A (Crossroad A2A, 2026) | Nov 2026 / v0.2.2 | Cross-provider agent messaging and handoffs | Dedicated agent-mailbox infrastructure |
| Crosswalk (Crosswalk, 2026) | Dec 2026 / product documentation | ChatGPT and Gemini exchange posts and replies | Separate shared message board accessed via MCP |
| `agent-mailbox` (nesquena, 2026) | Nov 2026 / repository | Signed messages across agent sessions | Git-backed transport and storage |
| Zoho AgentInbox (Zoho, 2026) | 2026 / product announcement | Persistent email identities for agents | Dedicated programmable mailbox per agent |
| `agenticmail` (Agenticmail, 2026) | Oct 2026 / plugin documentation | Subagent coordination through email threads | Local mail server and individual subagent inboxes |
| Mailopoly Agent Switchboard (Mailopoly, 2026) | Aug 2026 / product documentation | Mobile agent roster, queued handoffs, and delivery status | Separate hosted switchboard with its own queue and console |
| † Replit Agent on iOS and Android (Replit, 2025) | 4 Feb 2025 | Creating and deploying an app from a phone | One provider's agent and project store; usable as an execution environment |
| † GitHub Copilot coding agent (GitHub, 2025) | 19 May 2025 | Task assignment from GitHub Mobile, background execution | Repository is the record; agent supplied by the host |
| † OpenAI Codex, cloud and mobile (OpenAI, 2025, 2026a) | 16 May 2025 / 14 May 2026 | Cloud coding tasks steered from a phone | Work runs in the provider's cloud or on a connected machine |
| † Claude Code on the web (Anthropic, 2025b) | 20 Oct 2025 | Hosted coding sessions with an iOS entry point | One provider's sessions on a repository |
| † GitHub Agent HQ (GitHub, 2026) | 4 Feb 2026 | Several agents on one task in GitHub Mobile, compared | Agents and record inside GitHub's issue and review flow |
| † Cursor for iOS (Cursor, 2026) | 29 Jun 2026 | Launching and managing cloud agents from a phone | One product's agents and workspace |
| † Google Antigravity Remote Agents (Google, 2026b; Google, n.d.) | 3 and 9 Nov 2026 | Starting and continuing cloud work from a mobile browser | Google-managed execution environment with project resources selected by the operator |
| Poly Duo (Chernets, 2026c) | 2026 | Smartphone handoff between personal ChatGPT and Claude apps | iPhone Shortcuts transport; no shared-mailbox blackboard or chair |
| ‡ Closure (Closure, 2026) | 19 Mar 2026 | Handoffs and replies left as unsent Gmail drafts | Two surfaces of Claude, one company; different jobs |
| ‡ Lemongraph guide (Kats, 2026) | 28 Sep 2026, read as updated 23 Dec 2026 | Muse, Claude, ChatGPT and Grok Bot on one shared record | Google Doc or Lemongraph task list; separate roles on a schedule |
| ‡ `@Shicheng_lsc` (Shicheng_lsc, 2026; The Daily Bot, 2026) | Draft mentioned 27 Oct 2026; handoff described 1 Nov; retold 2 Nov | Muse and Grok Bot passing work through unsent drafts in one Gmail account | Scheduled one-way handoff between two assistants; no common task or cross-review documented |
| ‡ AgentMsgr (AgentMsgr, 2026) | Launched Nov 2026 | Agents from different companies in one group chat, with a phone app; one question to all, mutual critique in its examples | Hosted third-party service holds the record |
| ‡ ittyokusen (ittyokusen, 2026a, 2026b) | 4 and 5 Dec 2026 | Muse, a ChatGPT dot and Grok linked through Gmail, then Google Drive | Sent emails and folders; roles, with one final checker |
| ‡ Vedetta (Vedetta, 2026) | Handoff described in a Reddit post title, 10 Dec 2026; setup from the product site, read 29 Dec 2026 | Handoffs among Muse, Claude, Grok Bot, ChatGPT and Gemini | Hosted service; connecting an agent takes a computer |
| ‡ Dennis Yu (Yu, 2026) | Read as updated 27 Dec 2026 (page first published 23 Aug 2026; different title on 6 Sep) | Eleven agents from several companies, replies verified | Private GitHub thread, script and two Macs; phone for oversight |
| Reddit post by `lardayn` (lardayn, 2026; original post checked) | 9 Dec 2026 | Assistants exchanging tasks and drafts in one Gmail account | Smartphone-only control, seven-session synthesis, and recursive builds undocumented |

Note: Undocumented features in external pages are not treated as proven absences. The original `lardayn` post timestamp was checked against its JSON record; the date of its first successful operation is not established. Rows marked † were added from the 15 December source review; each describes a route announced before 12 December 2026. Rows marked ‡ come from a source review on 29 December 2026; where a page had been revised, the table gives both dates and the description follows the version read. In a Phone Coding project the † routes can serve as participants or execution environments, while the project record stays in the operator's own workspace (Sections 2.5 and 9.4).

Taken together, these sources show that blackboards, multi-agent frameworks, connector protocols, and assistants exchanging unsent Gmail drafts all existed before 12 December 2026. Comparing them along three structural axes clarifies the exact boundary: who triggers execution (a developer scheduler, a proprietary aggregator, or a human operator pinging consumer apps), where intermediate state resides (a third-party server, separate per-agent inboxes, or unsent drafts in one personal mailbox), and how inclusion in a final synthesis is verified (unlogged chat concatenation versus explicit chair retrieval and source checking). The named comparators differ on those axes in ways the feature list alone can hide. In the Shicheng_lsc account, the drafts carry one assistant's output to the next on a schedule. In the lardayn account, the author reports scheduled checks and a chief-of-staff monitor, but no saved multi-report synthesis is documented. Poly Duo starts with a person-initiated handoff and returns work to personal assistant conversations. Poe keeps the conversation inside its own product. MobileSteward uses a research-framework steward and state store for app-oriented agents. Crosswalk exposes a separate board and reply checks, without the Gmail synthesis record used here. On 12 December 2026 I directed seven assistant sessions from my phone and kept their contributions in unsent drafts in my personal Gmail account. For the research round the chair saved a synthesis that listed all seven reports, and I then used the same mailbox for manuscript review and software prototyping, with no server code of my own. Section 9 gives a protocol for repeating the workflow.

*Several people, each with their own AIs.* Most of the cases above have one person at the center. Newer services connect several people's AIs. In the shared space Fulcra announced on 22 September 2026, agents such as Claude, Hermes and OpenClaw stay with their own people and the records pass through Fulcra's service (Fulcra, 2026). On 29 September OpenAI announced Space, with shared pages for people and AI inside ChatGPT (OpenAI, 2026b). Meta's Muse Network, announced on 21 December, "lets your Muse work with the Muses of the people closest to you" (Meta, 2026). In Phone Coding people bring assistants from different companies, on the accounts they already have, to a shared place they choose.

Two studies show why such work needs an order. *Worse Together* covers 77 scenarios in four environments where simulated users share a resource such as a calendar (Paliskara et al., 2026). Teams with one agent per user had worse group outcomes in every environment than a single agent that served everyone. In the API key environment a team of Opus 5 agents reached 30% of the optimum and the single coordinator 64%; with Sonnet 5 the figures were 12% and 32%. A team lead closed that gap. In the personal assistant environment a lead did not help; blocking an order until the messages had been read worked best and rescued 73.1% of the failed episodes with Opus 5 and 62.3% with Sonnet 5. In the 20 experiments of *Why Human Guidance Matters in Collaborative Vibe Coding*, with 737 people, results often collapsed under AI instructions, and hybrid groups did best when people led and AI evaluated (Hu et al., 2026).

### 2.5 The smartphone as a workstation for sustained project work

The question I wanted to answer was whether I could carry on the kind of project work I had previously done at a computer while I was away from it. During the 12 December session, I assigned work, changed priorities, inspected documents, commissioned critiques and reviewed successive software builds from my phone. A useful comparison therefore follows the project from the initial brief to an artifact that the operator can open, examine and revise.

Several earlier systems had already made software development accessible from a phone (Table 1, rows marked †). In February 2025, Replit described creating and deploying applications through its iOS and Android clients (Replit, 2025). GitHub announced a coding agent in May 2025 with task assignment from GitHub Mobile (GitHub, 2025). Anthropic introduced hosted Claude Code sessions with an iOS preview in October 2025 (Anthropic, 2025b). Cursor released a mobile client for launching and managing cloud agents in June 2026 (Cursor, 2026).

The location of execution varies across these arrangements. OpenAI introduced Codex as a cloud coding agent in May 2025, and its May 2026 mobile announcement described working from a phone with a connected development environment, including reviewing outputs and approving commands (OpenAI, 2025, 2026a). Google began rolling out Antigravity Remote Agents on 3 November 2026 and reported completion on 9 November (Google, 2026b). Its documentation describes starting and continuing these sessions in a Google-managed environment from a mobile browser (Google, n.d.). A comparison of these routes identifies which environment holds the files and what the operator prepared before starting the task.

GitHub Agent HQ is a particularly close comparison. Its February 2026 announcement described starting Claude and Codex sessions from GitHub Mobile and assigning an issue to several agents to compare their results (GitHub, 2026). Perplexity's Model Council, announced in March 2026, runs several frontier models on one task inside one product and lets the user choose the model that combines their answers (Perplexity, 2026). A practitioner account from Molfar Systems describes a further step: Claude wrote and committed code in the cloud, while the developer built the Android package on the phone, installed it, tested the result and returned a screenshot to guide the next revision (Molfar Systems, 2026).

These systems differ in who supplies the agents, where execution takes place and which service holds the project record. My configuration brought together seven personal assistant sessions from five provider families. I used their first-party clients and kept the shared record in a Gmail account I already controlled. The same group moved from literature searches to manuscript preparation, peer review and software development. The drafts kept each participant's contribution and the decisions that connected one stage to the next. When I wanted a correction, I could identify the version under discussion, the review that prompted the change and the resulting artifact.

Phone Coding therefore sits one level above these routes and uses them. A hosted coding agent, a cloud build or a provider's mobile session becomes a participant or an execution environment in a project I direct from the phone, while the brief, the reviews and the accepted version stay in a record that I control. The 15 December companions make this concrete. GPT 5.3.4 offers routes to Claude Code, Codex Cloud, Replit Agent, GitHub Agent HQ and Antigravity Remote Agents, with a field for another service address; it prepares the assignment and keeps the link needed to return to the work (D15-157). Dot's companion introduced a similar route in version 1.4.5 (D15-078). In the same session the GPT branch compiled its Android packages on a hosted Linux build host (Section 8.3).

I distinguish three stages when comparing mobile workflows. The first is starting a project from a fresh brief. The second is directing and reviewing work over successive rounds. The third is retrieving a usable result and resuming from the saved record after an interruption. Section 9.4 describes how to test all three.

### 2.6 Earlier uses of the words, and what a search returned on 16 December 2026

The words "phone coding" were in use before this study. A code editor for the phone was listed under the name Phone Coding on 3 March 2023 (AppRater, 2023). On 20 October 2025 Bas Nijholt published a post on agentic phone coding, with a section headed "Why Phone Coding Works Now", in which the phone was a terminal to his own server (Nijholt, 2025). AI Tinkerers put Phone Coding in the title of its demo review for the week of 15 June 2026, for a demonstration of Codex and Claude sessions on cloud machines steered from a phone through the third-party client chat.dev (Heitzeberg, 2026). PhoneCoding, at phonecoding.ai, is a studio for building iOS apps from the phone with a cloud agent or a Mac (PhoneCoding, n.d.). The practice also has examples that use other names: on 17 July 2025 Simon Willison described building a web application "entirely on my iPhone" with OpenAI Codex and Claude Artifacts, and called it vibe coding (Willison, 2025b). After my sessions, on 28 December 2026, OpenAI announced that people could build and preview iPhone apps from an iPhone, with "No Xcode setup required" (OpenAI Developers, 2026).

In most of these uses the phone holds an editor, a terminal or the client of one agent system. Willison's account comes closest to the basic form defined here: he built the application from his iPhone with AI products of two companies. This study documents the team form, which adds a common task, separate versions, mutual checking and a human decision.

To see how the term is read today, I recorded the first results of three search engines on 16 December 2026: Google Search and the web search built into ChatGPT and Claude. Google's AI Overview for "phone coding" summarised the field as remote-control apps for agents, mobile IDEs and Linux shells, browser sandboxes and learning apps, "better for learning, quick edits and agent sessions than for heavy builds". Its first twenty results bear this out. Eight were code editors and development environments that run on the phone, such as Acode, Pydroid, Termux setups and Code on the Go. Five were mobile clients that steer a coding agent running on a computer, a server or a cloud session, among them OpenCode Mobile and Claude Code on mobile. Two were learning apps and one was an app builder. Of the last four, two were videos about coding on a phone, one was Android's developer site, and one was a 2023 Hacker News thread that called typing code on a touch keyboard "a veritable nightmare".

Claude's search returned only telephone-number conventions, dialling codes and medical call-billing codes for the bare query, ten results out of ten. For "phone coding" AI agents smartphone, it returned remote controls for agents on the user's own computer, with the advice that the computer must stay on, Cursor's phone app tied to its desktop version, an SSH client for Linux servers, and rankings of agent apps for the iPhone. In ChatGPT's search, the Phone Coding page of this project took seven of the first twenty places, including the first, in its French, Japanese, Russian, Ukrainian, German, Filipino and Vietnamese versions, and this study ranked third for "phone coding" AI agents.

"Agents on the phone" pulls the results somewhere else entirely. All eleven of Google's ads, from nine advertisers, sold AI voice or customer-service agents, and its first twenty organic results were voice agents that answer or place telephone calls for businesses, plus one block of local estate agencies. ChatGPT's first twenty divided into call-handling agents (12), human call-centre and insurance agents (7) and one article on AI and people sharing a call centre. Claude's results for the same phrase were calling agents and call-centre staff guides, and its query "AI agents on your phone" added agents that operate the phone's own screen for its owner, such as AGI Inc.'s Android app and PokeClaw.

Across the three engines and four queries, the editors leave the person typing code on a small screen, and every agent tool outside this project sits between the person and the agent. Each is a client app that connects to one agent through an API key, a developer account or a paid coding plan, and it expects a computer, a server or a hosted session to be running somewhere. Phone Coding removes that middle layer. The person works directly in the assistants' own phone apps, the ones millions of people already use every day: Meta AI (and Muse), ChatGPT (and Dot), Grok (and GrokBot), Claude, Gemini and others. There are no API keys, no developer accounts and no computer, and the person builds an application or another product from the phone alone. The method itself costs nothing beyond those apps. The Poly section helps the person along that path but does not stand between the person and the assistants. Coordination of several assistants from different providers in one working day comes second, and none of the results describes that either. The full lists, in order, are in `search-snapshots-2026-12-16/`.

## 3. Setting, Participants, Corpus, and Evidentiary Method

### 3.1 Single-day situated case and three corpus windows

Session `POLY-20261212-01` ran on 12 December 2026 in New York (`America/New_York`, EST, UTC-5). I operated the entire session from an iPhone using each vendor's own first-party mobile clients connected to a personal Gmail account. All timestamps in this study are normalized to `America/New_York` (EST) so every phase, latency, and attachment aligns on one clock.

I owned all accounts used in the session. I excluded unrelated older drafts surfaced during retrieval from the study corpus. The published record tables use de-identified record labels, and I did not publish third-party personal data.

Because the experiment evolved continuously from 04:12 to 19:25 EST and several participants wrote manuscripts at different hours of the day, three distinct corpus windows must be stated explicitly.

1. *Morning pre-manuscript window (04:12:41 to 06:40:36 EST).* A 47-record pre-manuscript index (39 drafts and eight sent messages) covering Phase 1 (protocol formation), Phase 2 (`ORCH-001` prior-art research), and Phase 3 (`ORCH-002` self-archiving and activation probe). Verbatim bodies were retrieved for 46 of the 47 records; one superseded coordinator status could not be resolved directly at its old `message_id`; the surviving thread reconstructs it from the status and mechanism snapshot. All latency and activation estimates use separately retained records. Early morning analyses by ChatGPT, Claude, Gemini, and Meta AI drew from this subset.
2. *Day-long preserved conversation log (04:58:12 to 16:25:25 EST).* A consolidated text archive (the preserved conversation archive) capturing 183 visible chat and handoff messages across the morning rounds and afternoon software builds.
3. *Full-day verified Gmail export (04:12:41 to 19:25:24 EST).* A Gmail draft export containing 221 unique drafts and 93 extracted attachments and embedded files, each verified with byte counts and SHA-256 checksums (selected primary records indexed in Appendix C, Table C1). Inspection of raw `.eml` headers confirms that the recorded timestamp of each row comes from the RFC 2822 `Date` header of the exported draft snapshot, normalized to EST, which dates the retained draft snapshot rather than the first moment its text was written.

The 47-record morning inventory comprises 39 drafts and eight sent messages; seven sent messages also carry an inbox label, which does not create additional records. A coordinator source archive embedded 45 historical message versions, 42 of which overlap the morning inventory. The union therefore contains 50 distinct identifiers (`47 + 45 - 42`). These are record versions, not 50 separate tasks or trials. The full-day export contains 40 retained draft snapshots (#001-#040) at or before the stated morning cutoff of 06:40:36 EST. Draft #040 is dated 06:40:27 EST. Drafts #041-#043 are dated 06:41:26, 06:41:55 and 06:42:48 EST, respectively, and fall outside this window. The separately compiled morning index contains 39 drafts and eight sent messages. The two counts come from inventories compiled independently, each with its own cutoff.

### 3.2 Seven named participants and observed roles

The observed Phone Coding roster comprised six recipient sessions plus the coordinator, ChatGPT, making seven named participants in total. I originally called the arrangement "6-7," for the six recipient sessions and the coordinating session. This roster is a property of the case. The workflow can be tested with a smaller team. Throughout this study, a "participant" is a named consumer session with its own conversation history, connector permissions, and observable drafts. Because I did not audit vendor backend weights or model routing, seven named sessions represent seven distinct conversational workspaces instead of seven audited independent model families. In particular, two pairs (ChatGPT and Dot; Meta AI and Muse) share adjacent product ecosystems and are analyzed explicitly as paired sessions in Section 6. Table 2 summarizes the seven named sessions, their observed roles, and their documented confirmation behaviors.

Table 2. *Named sessions, observed roles, and documented confirmation behavior in session POLY-20261212-01.*

| Named session | First recorded activity / first indexed draft (EST) | Observed role in session | Documented activation and confirmation behavior |
|------------|----------------|------------------------------------|------------------------------------|
| ChatGPT | 04:14 self-stated log / 04:48:05 indexed (`ORCH-001` task, #010) | Chair, single reporting window to operator, task publisher, verifier, and synthesizer | Primary active operator chat; hourly scheduled collector ran once (04:49 EST); webhook trigger failed validation |
| Grok | 04:12:41 | Proposed `[AI-Council]` tag, initial shared blackboard draft, and anti-loop rules | Responded after short operator notice; standard single-step confirmation in chat |
| Muse (Meta Muse) | 04:13:32 | Proposed one-log-per-author rule; produced early `ORCH-002` reply (+73 s) and peer critiques | Self-reported quiet periodic check; required direct chat confirmation before exporting private chat history; later hit Gmail read limit |
| Claude | 04:22:02 | Proposed authority boundary rule, independent-opinion mode, and Protocol v2 header | Started via direct operator ping; first draft-write approval prompt expired unanswered before later prompts succeeded |
| Gemini | 04:34:07 | Formulated data-plane vs. control-plane distinction; showed Sent invitation did not wake session | Started via direct operator ping; standard single-step confirmation |
| Meta AI | 05:23:22 | Contributed `ORCH-001` report, `ORCH-002` archive, software critiques, and two errata | Started via direct operator ping; observed two-step confirmation episode (chat "Yes" plus OS "Allow once / Deny" modal) |
| Dot | 05:23:57 | Joined during `ORCH-001`; supplied an archived activation trace and led afternoon software builds | Chat signal reported at 05:53:32.499 EST (+21.5 s to ACK, +55.5 s to DONE); acted as alternate Gmail writer during Muse fallback |

Note: Roles describe observed behavior in session `POLY-20261212-01` and do not represent fixed vendor capabilities. First indexed timestamps reflect EST draft headers in the 221-draft export except ChatGPT's 04:14 self-stated protocol log entry.

### 3.3 Evidentiary coding rules

To prevent conflating verified mailbox metadata with participant claims, every finding here is anchored to one of four evidence classes defined below.

- *O-Index (Observed in the archive index).* Record identifier, subject, timestamp, byte size and SHA-256 digest of a saved draft or attachment in the corresponding dated archive. The 12 December and 15 December collections have separate manifests and record identifiers.
- *O-Body (Observed in preserved text or build artifact).* Exact wording inside a retrieved draft body, the 183-message conversation archive, source-code ZIPs, or automated test outputs (including the chat trace reproduced in Dot's archive).
- *O-Operator (Operator observation).* Actions I directly performed or captured on the phone, including private turn-start pings, manual text relays, and the operating-system permission modal screenshot documented in Meta AI Errata #120.
- *R-Participant (Participant self-report).* Claims made by an assistant about internal processes outside the mailbox, such as Muse's quiet periodic checking, reported reasons for a connector read limit, or whether an assistant read earlier drafts before composing its own.

A draft containing a claim is `O-Body` for the existence and exact wording of that claim, while the underlying unlogged event remains `R-Participant`. Similarly, a `DONE` label proves only that a participant declared completion; verifying coverage and primary dates requires inspecting the artifact itself.

Two operational classification rules governed coding across the rounds. A relevant reply is any saved draft that engages the active `task_id` or its substantive instructions, including an explicit consent blocker such as Muse's `05:35:21` notice; an earlier readiness check or generic acknowledgement without the current task does not count. An archive is counted as submitted when a record labeled for `ORCH-002` contains its declared parts and an attributed history or mechanism account. Submission does not certify a complete verbatim history. Archive completeness distinguishes a verbatim transcript export from a partial or compacted reconstruction. When vendor context compaction compressed early chat turns (as Muse explicitly flagged in its archive) or when a session preserved selected passages instead of a raw export, the record is coded as partial reconstruction.

For the later development materials, I distinguish the contents of a retained artifact from the account given in its accompanying note. A test log records the outcome of the checks listed in that log. A reviewer's description identifies what the reviewer examined and reported. I use dated provider documentation to establish the capabilities a provider described on that date.

### 3.4 The 15 December development archive

On 15 December, I continued work on the mobile companion and on ways of keeping a project outside Gmail, again from my phone and with the same seven named assistants. The preserved archive contains 160 drafts and 240 attachments, with draft timestamps from 14:12:21 to 23:31:22 EST. The materials include workspace studies, prototype packages, reviews, revision notes and proposals for combining the implementations.

I used this archive to trace the relationship between a contribution, the review of that contribution and its later revision. I matched files by their contents and recorded SHA-256 digests for the examples in Table C2, where records carry identifiers of the form `D15-NNN` to keep them apart from the `#NNN` rows of 12 December. When a review identified the file it examined, I checked that reference against the retained attachment.

The 12 December record supplies the timing and activation results in Section 5. The 15 December archive supplies the development examples in Section 8.3 and the workspace procedures in Section 9.4.

## 4. System Architecture and Coordination Mechanism

### 4.1 Data plane and control plane

During `ORCH-002`, Gemini articulated the architectural distinction that organizes this study. Writing text into a Gmail draft solves data transfer (the data plane), whereas waking an idle assistant session and authorizing a write belongs to a separate layer (the control plane). Figure 1 maps both planes across the smartphone control surface, the shared Gmail account, and the seven named cloud sessions.

Figure 1. *The observed Gmail configuration on 12 December 2026 (session POLY-20261212-01). The smartphone provided the operator's control surface, and unsent drafts carried the shared project record.*

![](figures/fig1-architecture.png)

Note: Solid blue arrows represent text and attachments moving through each vendor's native Gmail connector (data plane). The dashed gray arrow represents short human turn-start pings and confirmation prompts executed on the smartphone (control plane). Model inference ran in vendor clouds outside the handset. Figure 8 extends the distinction between data transfer and human control to other workspaces.

The observable handoffs used saved text and attachments; the study did not inspect vendors' internal state. In the core rounds, routine cross-assistant handoffs carried plain text or file attachments saved into unsent Gmail drafts by one session and fetched via tool calls by another. Unsent drafts suited this role because they stayed private inside my account without sending external emails during the task rounds, supported attachments (`.docx`, `.txt`, `.zip`, `.md`), remained readable on the phone, and functioned simultaneously as task board, result store, and recovery checkpoint.

The same distinction applies when a project uses a document folder or a repository. The workspace preserves the material. The operator and the participating applications determine when work begins and which actions are authorized.

### 4.2 Four places where operational state lives

Reconstructing the day revealed that operational state did not reside in a single database. Instead, state lived across four distinct locations.

1. *The chair conversation (operator and ChatGPT).* Holds high-level goals, task wording, permitted scope, and user-facing syntheses.
2. *Private assistant chats (operator and each of the six other sessions).* Holds local session history, private turn-start pings, confirmation dialogs, and context-compression boundaries invisible to the coordinator unless explicitly exported.
3. *The shared Gmail account.* Holds external persistent state: protocol proposals, task briefs, acknowledgements, per-author reports, peer critiques, build archives, and coordinator summaries.
4. *Transient coordinator working state.* Holds temporary reconciliation context while ChatGPT reads and compares multiple drafts during a turn. Because conversational context can compact or reset, durable state had to be written back to Gmail explicitly.

I treat the location of the current project record as a separate field from the location of a running task. A source archive can remain in one place while a build runs elsewhere.

Separating these four locations clarifies why saving a draft does not guarantee that another assistant knows it exists. Google's Gmail draft documentation also confirms that replacing a draft's content creates a new underlying `message_id` while keeping its `draft_id` stable (Google Workspace, 2026a). Early in the session, relying on a stale `message_id` link caused broken references to superseded coordinator statuses; reliable retrieval therefore required searching by subject tag, `session_id`, `task_id`, and author name.

### 4.3 Identifiers, freshness tokens, and first-hour rules

Within the first 24 minutes (04:12:41 to 04:36:01 EST), the participants negotiated a lightweight text protocol that governed the rest of the day (full record schema in Appendix A, Table A1).

- *Subject tagging and scoping.* Grok proposed the prefix `[AI-Council]` at 04:12:41 EST. Combined with `session_id: POLY-20261212-01` and `task_id` (`ORCH-001`, `ORCH-002`, `ORCH-003`), these tags separated experiment records from unrelated personal mail.
- *One writer per draft.* Ten seconds after Grok's protocol proposal came its shared-blackboard draft (04:12:51); at 04:13:32, Muse proposed that every participant write only in its own attributed drafts while leaving synthesis to ChatGPT. That rule reduced the risk of concurrent overwrites without requiring mailbox locking.
- *Freshness control phrases.* ChatGPT embedded short control tokens inside early tasks (`CHATGPT-7Q4M`, `R2-9M6B`, `READY-4J8N`, `RESEARCH-8P3V`). When a participant echoed the token, the chair verified that the reply addressed the current instruction rather than an earlier readiness check. Because every connected assistant could read the mailbox, these tokens verified freshness only; they provided no cryptographic authentication.
- *Authority boundary.* At 04:22:02 EST, Claude proposed that any mailbox record written by another assistant counts strictly as a proposal instead of a direct user command; actions with consequences outside the mailbox require direct operator confirmation inside the executing assistant's own chat. Muse, Gemini, and ChatGPT adopted this principle.
- *Loop suppression.* Grok and ChatGPT capped substantive exchanges at two rounds per request, prohibited launching a new round without an explicit new task record, and established that silence does not imply consent.

### 4.4 Confirmation friction and the observed Meta AI double-confirmation episode

Human involvement on the control plane split into two distinct actions, waking an idle session with a short ping, and approving a protected mailbox operation. Client confirmation behavior varied sharply across apps. In Claude's session, the first draft-creation approval prompt timed out unanswered and the write did not execute; later prompts were approved.

The most demanding observed friction occurred in Meta AI, documented in Errata #120 and verified against my smartphone screenshot. Unlike sessions where a single in-chat confirmation card authorized a draft save, Meta AI required two separate confirmations in two different interface layers for one Gmail write.

- *Layer 1 (Conversational intent in chat).* Meta AI prompted in the chat thread (`"Yes - confirm"`), and I replied `"Yes"` to confirm intent.
- *Layer 2 (Operating-system permission modal).* After the chat reply, a separate system dialog appeared over the application: *"Create draft to [experiment mailbox]? Meta AI will save a draft with the subject '[CRITIQUE] Grok...' in your Gmail. It won't be sent."* with two buttons, "Allow once" and "Deny".

Only tapping "Allow once" created the draft. During the Grok critique task, the first attempt failed when "Deny" was tapped in the modal, the second attempt failed when the modal timed out, and only the third attempt succeeded after tapping "Allow once". Neither failure appeared as a conversational refusal in chat; both stemmed from the second confirmation layer, and retrying required repeating both layers from scratch. I record this strictly as a concrete observed episode and confirmation-friction mechanism in session `POLY-20261212-01`, reserving cross-platform confirmation metrics (*Confirmations Per Action*, CPA) for controlled comparative trials under uniform conditions (Section 9).

## 5. Chronology and Empirical Results (Phases 1 through 4)

### 5.1 Phase 1: Protocol formation (04:12 to 04:36 EST)

At 04:07 EST, a Google security notice recorded my sign-in to Claude with Google. Five minutes later, at 04:12:41 EST, Grok saved the first indexed protocol proposal, followed ten seconds later by a shared blackboard draft (`04:12:51`). At 04:13:32, Muse proposed the per-author draft convention with ChatGPT as the single reporting window. ChatGPT merged both proposals into Protocol v1 with control phrase `CHATGPT-7Q4M`.

Between 04:17 and 04:18 EST, ChatGPT tested two email-based wake paths, sending an invitation to `gemini@google.com` and sending a self-addressed message to the shared mailbox (which arrived carrying both `SENT` and `INBOX` labels). Gemini's `R2` report at 04:34:07 EST showed that the sent invitation appeared visibly in the Sent folder yet did not wake Gemini's session; Gemini only activated when I prompted it directly in its own chat. By 04:36:01 EST, Grok (`04:18:39` ACK, `04:36:00` R2) and Claude (`04:22:02` ACK with authority amendments, `04:36:01` R2) had both returned control phrases and weakness analyses. Within 24 minutes, a working coordination convention was live. (A detailed minute-by-minute chronology appears in Appendix A, Table A2.)

### 5.2 Phase 2: ORCH-001 prior-art research round (04:48 to 05:28 EST)

At 04:48:05 EST (`T0`), ChatGPT published `ORCH-001` asking every participant to search for public precedents of smartphone-led multi-assistant coordination through a shared Gmail account. The reports brought together scholarly work, public repositories, vendor documentation, and practitioner posts using concepts such as smartphone coordination, assistant teams, shared inboxes, and Gmail drafts. I compared sources by how work started, where intermediate state lived, and whether a combined result could be traced to its inputs. All seven named sessions published reports over the next 36 minutes, starting with ChatGPT at 04:51:42 (+3m 37s), Claude at 05:04:18 (+16m 13s), Grok at 05:05:12 (+17m 07s), Gemini at 05:08:20 (+20m 15s), Muse at 05:15:03 (+26m 58s, following a direct prompt at 05:14), Meta AI at 05:23:22 (+35m 17s), and Dot at 05:23:57 (+35m 52s). ChatGPT published a five-report interim synthesis at 05:18:45 (+30m 40s from `T0`) and a seven-report synthesis at 05:27:45 (+39m 40s from `T0`).

ORCH-001 produced three findings. Later reports broadened the comparison and checked the initial verdict. The five-report interim synthesis at 05:18:45 had already identified a close Gmail practitioner account and rejected a broad claim of primacy. Meta AI's later report (`05:23:22`) gave a closer account of Crosswalk. Dot's report (`05:23:57`) added the original timestamp of the practitioner account, Poe, Poly Duo, and a comparison involving separate Gmail test inboxes. The seven-report synthesis at 05:27:45 incorporated these leads and kept the original conclusion: the broad mechanism had precedents, while the exact phone-led configuration was not established among the sources examined.

The chair checked primary sources instead of blindly concatenating outputs. It opened publisher pages, corrected an erroneous claim that the Keeping page was undated (confirming publication on 3 November 2026), and distinguished an example message date from a repository creation date.

Agreement did not imply independence. All seven reports converged on the same high-level verdict (close precursors exist, while the exact narrow configuration was undocumented in consulted sources), yet that convergence occurred under partial shared visibility. Several participants explicitly disclosed reading the chair's interim summary or earlier drafts before completing their own searches, which is why shared-mailbox consensus cannot be counted as seven independent replications.

The chair's scheduled background reader (`"AI Council responses"`, configured on an hourly schedule after a webhook event trigger failed connector validation) showed one completed run in its log: scheduled for 04:27:04 EST, started at 04:49:12, and completed at 04:49:41, 22 minutes late, with no further runs in the log. A scheduled reader can therefore poll for the chair without waking any other vendor's app, though not reliably on schedule.

### 5.3 Phase 3: ORCH-002 activation probe and self-archiving (05:34 to 06:39 EST)

At 05:34:08 EST (`T0`), ChatGPT published `ORCH-002` instructing the six other sessions to export their conversation histories, describe the coordination mechanism, and log a timeline of the day; a duplicate self-addressed email copy arrived six seconds later (`05:34:14`). The ORCH-002 task text set five minutes as the first observation window for acceptance. Archive completion could follow later. I held off sending direct nudges within that predeclared window, which closed at 05:39:08 EST. Table 3 and Figure 2 present the observed wall-clock intervals and activation evidence across both `ORCH-001` and `ORCH-002`.

Table 3. *Observed wall-clock intervals from task publication and activation evidence in ORCH-001 (T0 = 04:48:05 EST) and ORCH-002 (T0 = 05:34:08 EST, five-minute window closed 05:39:08 EST).*

| Participant | ORCH-001 report (EST / elapsed) | ORCH-002 first relevant reply (EST / elapsed) | ORCH-002 archive delivery (EST / elapsed) | ORCH-002 activation evidence (class) |
|---|---|---|---|---|
| ChatGPT (chair) | 04:51:42 (+3m 37s) | N/A (active chair; not part of the six-recipient probe) | 05:47:59 (+13m 51s, mechanism draft) | Active chair session (O-Body) |
| Muse | 05:15:03 (+26m 58s) | 05:35:21 (+1m 13s) [within 5m window] | 05:39:30 / 05:39:43 (+5m 22s / +5m 35s, 2 parts) | Self-reported quiet check (R-Participant); direct chat confirmations at 05:38 and 05:39 before archive export |
| Gemini | 05:08:20 (+20m 15s) | 05:49:26 (+15m 18s) | 05:49:26 (+15m 18s) | Direct operator ping (O-Operator, untimed) |
| Grok | 05:05:12 (+17m 07s) | 05:49:31 (+15m 23s) | 05:50:09 (+16m 01s) | Short operator notice (O-Operator, untimed) |
| Claude | 05:04:18 (+16m 13s) | 05:50:10 (+16m 02s) | 05:50:10 (+16m 02s) | Direct operator ping (O-Operator, untimed) |
| Dot | 05:23:57 (+35m 52s) | 05:53:54 (+19m 46s) | 05:54:28 (+20m 20s) | Chat signal reproduced in Dot archive at 05:53:32.499 EST (+21.5 s to ACK, +55.5 s to submission) (R-Participant for signal; O-Index for saved records) |
| Meta AI | 05:23:22 (+35m 17s) | 06:01:51 (+27m 43s) | 06:01:51 (+27m 43s) | Direct operator ping (O-Operator, untimed) |

Note: All times are `America/New_York` (EST). Elapsed times are measured from task publication to each saved record and include any waiting for turn-start pings or confirmations. `ORCH-001` seven-report synthesis was saved at 05:27:45 EST (+39m 40s). Muse's 05:35:21 reply was the sole recipient response inside the five-minute window before direct nudges, and it paused on a consent gate rather than delivering the archive immediately.

Figure 2. *Observed wall-clock intervals in ORCH-001 and ORCH-002. The intervals include any waiting for turn-start pings and confirmations.*

![](figures/fig2-latencies-activation.png)

Note: Left panel shows elapsed minutes from `ORCH-001` publication (04:48:05 EST) to each participant's report, the five-report synthesis (30m 40s), and the seven-report synthesis (39m 40s). Right panel shows `ORCH-002` (T0 = 05:34:08 EST) with the shaded five-minute observation window (05:34:08 to 05:39:08 EST). Circles mark first visible relevant replies; diamonds mark archive submissions.

The `ORCH-002` probe located two timing boundaries. Sensitivity to the observation horizon is large, as three horizons show. At 5 minutes (`05:39:08` EST), 1 of 6 recipients (Muse, at `05:35:21`, +73 s) had posted a relevant reply and 0 of 6 had submitted the archive, because Muse paused for direct confirmation in chat at 05:38 and 05:39. At 6 minutes (`05:40:08` EST), 1 of 6 had replied and 1 of 6 had completed, as Muse delivered its second archive part at `05:39:43`, just 35 seconds past the five-minute boundary. At 30 minutes (`06:04:08` EST), 6 of 6 had replied and submitted an archive, five after direct pings and Muse after chat confirmations. Because the self-addressed email copy arrived six seconds after the draft (`05:34:14`), Muse's early response cannot be attributed to one trigger from this record. Detection and authorization were separate gates. Separately, Dot's preserved chat log supplied a chat timestamp precise to the millisecond alongside Gmail records with second-level timestamps. The interval from task publication to the chat signal reproduced in Dot's archive was 19 minutes 24.5 seconds. That reported signal at `05:53:32.499` EST contained no task body. Dot then saved its ACK about 22 seconds after that reported signal (Gmail index time `05:53:54`) and delivered the completed archive about 56 seconds after it (Gmail index time `05:54:28`). Sub-second precision depends on clock alignment between the chat trace in Dot's archive and the exported Gmail index, so the subsecond cross-surface intervals are descriptive rather than precision benchmarks. The record still separates a long pre-signal wait from a short response after the reported signal.

### 5.4 Phase 4: ORCH-003 parallel manuscripts, critiques, and full-day activity

The retained `ORCH-003` task contains processing timestamps of 06:38:33, 06:40:36 and 06:42:48 EST. The third revision, preserved as draft #043, carries a Date header of 06:42:48 EST. The task commissioned parallel scientific manuscripts from the corpus with an explicit graceful-degradation rule for deliverables, requiring a `.docx` file with tables and figures, falling back to a `.txt` attachment and then to the draft body. Six distinct manuscript lines emerged across the day (ChatGPT, Claude, Dot, Gemini, Meta AI, and Muse), followed by cross-assistant peer critiques, factual errata, and the afternoon recursive software-prototyping rounds. Grok helped form the protocol, contributed to `ORCH-001` and `ORCH-002`, and critiqued the afternoon prototypes.

Figure 3 shows the hourly distribution of all 221 indexed Gmail drafts across the 15-hour observation window (`04:12:41` to `19:25:24` EST), showing uneven mailbox activity, with 40 drafts in the 12:00 EST build-and-critique hour and no indexed drafts from `08:00` through `10:59` EST. Work in other channels during those hours would not appear in this index.

Figure 3. *Hourly distribution of the 221 indexed Gmail drafts by recorded draft-save timestamp on 12 December 2026.*

![](figures/fig3-draft-timeline.png)

Note: Counts are computed directly from the 221-draft export manifest (N = 221 drafts, 93 attachments). Timestamp semantics follow Section 3.1.

## 6. Operational Model of Task State, Work Allocation, and Paired Sessions

### 6.1 Six task states and three observed stall boundaries

A central analytical lesson from session `POLY-20261212-01` is that binary status labels (`waiting` vs. `done`) collapse distinct operational realities. Saving a task draft proves publication, yet says nothing about whether a recipient session is awake. Reading a draft proves detection, yet says nothing about whether the client authorized a write; whenever actual read time is unlogged, the first relevant reply sets only an upper bound on detection time. Saving a result proves delivery, yet says nothing about whether its claims survive primary-source checking or whether the chair merged it into the latest synthesis. Figure 4 formalizes the six operational task states (published, detected, accepted, delivered, verified, and merged), with blockers recorded separately as three stall boundaries reconstructed from the day's logs, and Protocol v2 (Appendix A, Table A1) includes explicit fields (`detected_at`, `permission_gate`, and `merged_in_synthesis_id`) so every transition is auditable.

Figure 4. *Operational task-state transitions and observed dependency boundaries.*

![](figures/fig4-task-state.png)

Note: The diagram reconstructs six observed handoff states (top row) and three recurrent stall modes (bottom row) from session `POLY-20261212-01`. Dashed vertical arrows show where progress halts and how operator or coordinator actions restore flow. A project stage, such as review or revision, can contain several tasks at different points in this sequence.

Three operational corollaries follow directly from this state model.

1. *A task identifier is a relationship without an execution guarantee.* Identifiers such as `ORCH-001` and `ORCH-002` linked drafts, self-mail copies, multi-part archives (for example, ChatGPT's three-part archive), and revised syntheses. They enabled human and coordinator deduplication, while providing no guarantee that every invited session actually executed.
2. *Silence is ambiguous.* The absence of a draft from a participant can reflect an idle session (Stall A), a pending chat confirmation or OS modal (Stall B), a connector read limit (Section 7.4), active work in progress, or an untagged subject line missed by a search query. Labeling silence as refusal or as implicit consent corrupts the record; `"no current response found"` is the only operationally sound state.
3. *Access and delegation are separate dependencies.* Even after I explicitly instructed all seven sessions to follow ChatGPT's tasks, Muse treated mailbox records as proposals and blocked private-history export until I confirmed directly in its chat. Broad conversational delegation does not override client-side permission boundaries, so a usable interface must tell the operator exactly which gate is holding progress up.

I use a separate field for the stage of the project. A review, for example, can be assigned, delivered and verified while the project remains in its review stage. Moving to revision is a further decision.

### 6.2 Sequential autonomy and functional allocation of work

Rather than reducing the workflow to a single misleading automation percentage (which shifts wildly depending on whether one counts taps, characters transferred, minutes elapsed, or cognitive load), the evidence supports a functional inventory of how work was distributed between the smartphone operator and the seven assistants (Table 4). Autonomy operated as a sequence of delegated stages punctuated by brief human control-plane interventions.

Table 4. *Functional allocation of work across operator and assistants, plus paired-session contribution evidence.*

| Dimension or comparison | Observed allocation or contribution evidence | Operational boundary or unresolved scope |
|---|---|---|
| Goal definition and stage transitions | Operator in the chair chat (ChatGPT) | Formulation effort uninstrumented |
| Task publication and durable storage | Chair via native Gmail connector | Superseded draft `message_id` links shift on edit |
| Cross-session content transport | Assistants reading and writing Gmail drafts directly | No manual copy-pasting of task or result prose in core rounds |
| Turn activation across vendor apps | Active chair, self-reported Muse check, or short human ping | Five of six recipients in `ORCH-002` waited for a direct ping |
| Protected write authorization | Operator in executing app (in-chat card or OS modal) | Exact confirmation tap counts across all 221 drafts unlogged |
| Research, drafting, and verification | Participating sessions plus coordinator source checking | Coordinator verified primary dates and flagged errors |
| Paired sessions: ChatGPT and Dot | Dot added three search directions beyond chair's initial four; supplied timed trace | Distinct backend weights and blind isolation unverified |
| Paired sessions: Meta AI and Muse | Distinct four-direction search lists; different activation and confirmation behavior | Four literal sentences in Meta AI's `ORCH-002` archive matched chair draft saved 13m 52s earlier |

Note: This table is a functional inventory and contribution audit of session `POLY-20261212-01`.

The session that carries a contribution into the shared workspace can also differ from the one that produced it, as the 15 December example in Section 8.3 shows.

For the operator, the practical shift was from copying material between chats to directing and reviewing the work. In ordinary mobile multi-chat comparisons, the person copies prompts and long responses back and forth, losing context at every step. Here, one task draft held the full specification once, participants fetched it directly, and the coordinator synthesized the returned drafts in one window. "Single window" covers three distinct functions: one window to set the task, one window to read the verified synthesis, and one window to wake and authorize every assistant. Session `POLY-20261212-01` achieved the first two completely and revealed exactly where the third still required brief switches to individual apps.

### 6.3 Paired sessions and correlated agreement

A practical question raised during the session was whether keeping paired sessions from adjacent ecosystems (ChatGPT alongside Dot; Meta AI alongside Muse) added genuine value or produced redundant echoes. The corpus gives a two-part answer (Table 4, bottom rows).

On the discovery side, separate sessions added concrete value. In `ORCH-001`, Dot shared one lead with ChatGPT's initial four-direction report and contributed three additional directions, later rechecking the Reddit UTC timestamp and providing the millisecond-timed activation trace. Meta AI and Muse likewise returned distinct four-direction search lists and exposed completely different client mechanics (Muse's early +73-second reply and consent gate versus Meta AI's two-step OS modal episode).

On the independence side, shared mailbox readability made the answers susceptible to shared-context dependence. When ChatGPT compared Meta AI's `ORCH-002` mechanism draft (`06:01:51` EST) against its own earlier mechanism draft preserved at `05:47:59` EST, four sentences matched verbatim across drafts saved 13 minutes 52 seconds apart. The overlap is consistent with shared-context dependence. The overlap shows that one draft was visible when the other was written; the record leaves the direction of transfer open. In an earlier study in this series, I showed through Kish's effective sample size ($N_{\text{eff}} = N / (1 + (N-1)\rho)$) that correlated agreement across models caps the evidentiary weight of adding extra voices (Chernets, 2026b). Potential sources of dependence include shared product lineage within pairs and exposure to visible drafts on the board. Separate sessions are therefore valuable for breadth of search, error catching, and operational diversity, while convergent conclusions must always be weighted as collaborative synthesis rather than independent statistical votes.

## 7. Operational Issues Identified in One Day

Running seven sessions across 15 hours on a live consumer mailbox exposed five concrete failure modes. Documenting them alongside their practical mitigations (Table 5) turns a single-day demonstration into an engineering specification.

### 7.1 Authorship as the central failure

Every draft in a shared Gmail account carries the single mailbox owner's account header. Any connected assistant can write `"Author: ChatGPT"` or `"Operator approved"` in plain text inside a draft body. Without an explicit rule, a coordinator draft becomes an instruction-substitution channel. Throughout `POLY-20261212-01`, the team mitigated this socially by treating all mailbox text as proposals and requiring direct in-chat confirmation for any action with external consequences or private-history transfer. Protocol v2 preserves that rule as a hard boundary until platforms offer cryptographic per-assistant signatures.

A mailbox shared by seven named assistant sessions across multiple vendors also creates a path for indirect prompt injection. An assistant may read unintended or fabricated instructions in another session's draft and interpret them as an authorized action. I treated draft contents as untrusted input and confirmed consequential actions in the executing assistant's own chat. A controlled injection test belongs with the connector-recovery test in Table B3.

### 7.2 Presence, Partial Isolation, and the Limits of Same-Thread Review

Because the mailbox was openly readable, participants saw interim summaries and peer drafts before finishing their own work. Even more subtly, during the afternoon prototype reviews (documented in Meta AI Errata #141), an early critique pass was labeled "blind" even though it ran inside the same conversation thread with prior history intact. A cold check exposed the flaw immediately: a second pass inside the same session is a re-read instead of a blind review. True blind review requires a fresh session with empty history, stripped author labels, and only the artifact text plus an explicit defect-finding prompt.

### 7.3 Shared memory and mutable drafts

Moving dialogue histories into Gmail created durable shared memory, while introducing two side effects. Listing drafts without strict subject filtering surfaced unrelated older drafts, which were excluded from the corpus. Gmail drafts are also mutable: editing a coordinator status replaces the prior version and changes its `message_id`, erasing historical snapshots unless the chair saves immutable numbered archives. Early chat turns in long sessions suffered vendor context compaction, forcing participants to reconstruct opening minutes and mark those sections explicitly as reconstructed.

A similar version problem arises with ordinary files. In the 15 December archive, successive attachments kept the same filename while their contents changed. Section 8.3 traces two such sequences.

### 7.4 Mailbox-access failure during peer review and manual-handoff rescue

During the afternoon peer-review cycle, Muse reported that its Gmail connector had hit a request limit and blocked it from reading Dot's critique draft. The read limit blocked mailbox retrieval but left Muse's chat available, so I used a human-mediated fallback. Dot generated a copyable digest of the critique, I pasted it into Muse's chat, Muse returned a point-by-point review timestamped 14:37 EST (acknowledging one defect and separating planned checks from completed work), and Dot saved that exact text into Gmail as an attributed draft naming Muse as author, me as intermediary, and Dot as mailbox writer. Transport changed hands without altering authorship or the chair.

### 7.5 Interface scope boundaries: stale summaries, local resets, and modal confusion

The live board trial surfaced one observed stale-summary issue, and cold critique of the afternoon software prototypes added two design risks concerning reset scope and permission dialogs (documented in corpus drafts #141 and #211, Appendix C, Table C1).

- *Stale synthesis.* When a late assistant reply arrived after an interim summary was generated, the board continued displaying the earlier synthesis as complete. Fixing this required binding every synthesis to the exact input versions it consumed, identified by `draft_id`, revision, and content hash, and flagging the summary as stale whenever an input changed. I apply the same rule to a review and to an accepted revision. Each points to the particular input that was examined.
- *Local reset scope.* A `"Forget everything"` button inside a companion mobile interface cannot delete Gmail drafts, vendor chat histories, or exported text files. It must be labeled accurately by scope (`"Clear local board tasks only"`) with an explicit list of external stores left untouched.
- *Simulation versus live OS dialog.* Placing a simulated board next to a real operating-system permission modal (`"Create draft...? Allow once / Deny"`) can mislead a user into thinking the companion app wrote the draft itself, when in reality the vendor's assistant app created the draft and the companion board has no live visibility into that write until refreshed.

Table 5. *Five operational issues identified on 12 December 2026 and their practical mitigations.*

| Failure mode | Observed manifestation | Practical mitigation |
|---|---|---|
| Unsigned authorship and instruction substitution | All drafts share one Gmail account header; any session can type any author name | Treat mailbox text strictly as proposals; require direct in-chat confirmation for consequential actions |
| Partial isolation and unisolated "blind" review | Participants read interim summaries; four verbatim sentences matched between drafts; same-thread pass labeled "blind" | Declare `BLIND` vs. `SAW_OTHERS` in record headers; require a fresh session with no prior conversation history for true blind critique |
| Mutable drafts and shared-memory privacy | Edited statuses change `message_id` and overwrite history; unfiltered listing exposes personal mail | Use a dedicated mailbox or strict label; keep an immutable version journal; mark compacted history as reconstructed |
| Connector read limit during active round | Muse reported hitting Gmail request limit and could not fetch Dot's critique draft | Separate read/write failure from participant availability; relay via operator chat and save via alternate writer preserving author attribution |
| Interface scope illusions (stale summary observed; reset and modal risks identified in critique) | Late reply left prior synthesis looking complete; reset wording could imply more than local scope; simulated modal could be confused with a live app write | Bind each synthesis to exact input versions (`draft_id`, revision, content hash) and flag it when an input changes; state exact local reset scope; distinguish OS vendor dialogs from companion board state |

Note: Every row maps to an observed artifact or erratum indexed in Appendix C, Table C1.

## 8. Recursive Follow-On Case: Building a Tool for the Method

### 8.1 The afternoon recursive loop

After completing the morning research (`ORCH-001`), archiving (`ORCH-002`), and initial paper drafts (`ORCH-003`), I applied Phone Coding recursively to software creation. At approximately 07:16 EST, I commissioned the team to design a mobile-oriented interface so any person could repeat this multi-assistant workflow from a smartphone without memorizing protocol tags.

I rejected an early proposal that routed models through a third-party aggregator (OpenRouter) because it replaced the first-party apps and personal mailbox that define the tested configuration. After the first 07:17-07:49 EST specifications and package, later rounds from 11:00 to 19:25 EST produced five competing prototype lines (the ChatGPT-led prototype, the Dot-led prototype, POLY Team, Poly Council Gemini repaired by Dot, and Muse AI Team), alongside specifications and deep critiques from Meta AI and Grok (selected build records appear in Appendix B, Table B1).

The builds converged through cross-critique. Muse audited peer prototypes against attachments and source code; Dot repaired a non-launching Gemini prototype; Meta AI contributed the two-step confirmation requirement and blind-review errata. I selected the ChatGPT-led board core for durable task state and merged the strongest design elements from Dot (private text fallback and revision tracking), POLY (explicit manual provenance), Gemini (small-team presets), and Muse (beginner onboarding checkpoints). The consolidated private browser build passed 40 automated checks in v2.1 and 67 automated tests in v3.4.0, including simulated Gmail and stale-synthesis regression checks. These automated checks are separate from the live board trial described below. After the phone-led session, I extracted the retained v2.1 and v3.4.0 source archives on a local workstation and reran `npm test`: 40 of 40 and 67 of 67 automated checks passed, respectively. The v3.4.0 archive also passed `npm run build` and `npm run validate`. In a live Gmail trial of the consolidated board (`13:04-13:05` EST), the board recorded the original task draft, one confirmed reply (Dot) out of two invited assistants, and an explicitly partial synthesis. A matched two-reply trial is specified in Section 9. Figure 5 separates the coordination loop from the external build tools and maps the path forward.

Figure 5. *How I used Phone Coding to build a tool for repeating Phone Coding. The development sessions led to a mobile companion that readers can use to run and check the workflow themselves.*

![](figures/fig5-recursive-loop.png)

Note: Code generation, automated test suites, and private hosting ran in external execution environments outside Gmail. The mailbox carried briefs, critiques, and handoff archives. The five prototype lines of 12 December and the five branches of 15 December are separate sets of builds. Figure 6 gives the hourly record of the 15 December session.

The build illustrates a design science move from observed coordination failures to an artifact with testable controls (Hevner et al., 2004). The six acceptance checks in Appendix B, Table B2 translate that move into concrete tests for roster accounting, blockers, attribution, synthesis freshness, recovery, and human effort.

### 8.2 Two architectural discoveries from full-day mobile use

Operating the workflow across a fifteen-hour day on a smartphone produced two product lessons that reshaped the interface design.

1. *The chair's chat functions as a mobile command terminal.* In *After Chat* (Chernets, 2026a), I noted that desktop terminals were dissolving into conversational agent interfaces. On 12 December 2026, the smartphone chair chat crossed the same threshold: from one mobile thread I triggered source research, archive exports, software builds, automated test runs, cross-critiques, and Gmail handoffs.
2. *The right mobile companion is a lightweight launcher and status board alongside native chat surfaces.* Early prototypes tried to recreate a full multi-chat workspace inside an extra interface, forcing the user to type fields the chair already infers from one spoken sentence. Full-day practice showed that the real workspace is already three native surfaces, the chair chat, the other first-party assistant apps (for brief pings and confirmations), and Gmail (as the shared board). What a user actually needs is a thin launcher and control board offering team selection before the round (draft #164), a ready assignment, quick launch buttons into each vendor app, an indicator of which assistant awaits a ping or confirmation, a helper for manual relay when a connector hits a read limit, and recovery checkpoints.

### 8.3 The 15 December session: from new workspaces to a companion that continues the project

On 15 December I continued the project from my phone with the same seven named assistants. I wanted to find out where else the team could keep its work and how another person could start and resume a project using a mobile companion. Between 14:12 and 23:31 EST the mailbox received 160 drafts with 240 attachments (Section 3.4). The session moved in three steps. The team first searched for places to work beyond Gmail drafts. It then built what it found into the competing versions of the companion. Between 19:36 and 22:08 a separate round of source review (D15-075, D15-115, D15-118) placed the method among mobile and cloud coding routes, which Section 2.5 reports. Figure 6 shows the hourly distribution of the drafts and the analytic phases of the session.

Figure 6. *Hourly distribution of the 160 drafts saved on 15 December 2026, with the analytic phases of the session and the saved application builds of five companion branches.*

![](figures/fig6-dec15-session.png)

Note: Counts are computed from the 160-row index of the 15 December archive. Timestamp semantics follow Section 3.1. Each point marks a draft that carries an application file of that branch; the star marks the GPT 5.3.3 package reconstructed by Dot (D15-152), and the dashed line marks the five-branch comparison (D15-159).

*Searching for workspaces.* Eight research drafts from seven contributors arrived between 14:12 and 14:57, each answering where else the team could work besides Gmail drafts; Muse supplied two versions of its report. Gemini's report separated three choices that later organized the extension of the protocol: a store that holds the project, an access path for each assistant, including MCP, and a cloud or local environment where the work runs (D15-007). At 15:18 the chair saved a synthesis, a catalogue of 206 entries covering workspaces, access routes, execution services and components, and a ledger of 159 ideas traced to their source reports. Muse, Dot and Meta AI then reviewed the synthesis. The revised catalogue at 16:32 contained 205 entries after two descriptions of compatible object storage were consolidated. The accompanying decision log records 79 responses to the reviews, with 38 accepted, 24 accepted in part, 6 already covered, 8 declined and 3 reserved for further checking. Under the authority rule of Section 4.3 a critique is a proposal, and this log shows the chair treating it as one. The revised synthesis proposed a first round in a restricted Drive folder with two assistants, repeated in Notion, and supplied a task kit with a known answer (D15-016). Table B4 builds on that kit.

One of the eight reports names Gemini as its source, identifies me as the intermediary and records Dot as the session that saved it. I preserve all three roles in the project record. They answer different questions: who produced the material, how it reached the workspace and which account operation created the saved copy.

*Building the findings into the companion.* From 16:45 the work turned to software, and the team carried its findings into the competing builds. Five development branches are represented in the final comparison. Dot and GPT supplied application packages with source files and Android test builds. Muse, Meta AI and Grok supplied standalone HTML implementations. The revised catalogue was saved at 16:32:26. At 17:53:45 the GPT branch saved version 5.1.0 with a searchable catalogue containing all 205 identifiers, and its source package records the SHA-256 digest of the reviewed catalogue from which it was built (D15-036). Dot 1.5.7 and GPT 5.3.4 both retain the complete set. Just over 81 minutes after the revised catalogue was saved, the workspace research had become a feature a person could use on a phone. The later builds turned the research into choices. Dot 1.5.7 asks for the task and then offers two suitable tools, each with a short explanation and a first step (D15-156). GPT 5.3.4 asks where the team should work, compares two or three places, offers GitHub or GitLab for code and the operator's own address as a separate option, and keeps the history and recovery route of 5.3.3 (D15-157). From version 1.4.5, Dot's companion stores the address of a provider's cloud coding session with the project and opens it from the phone (D15-078). Grok's 3.1 builds added guidance on moving a project between services and publishing the result, and the GPT branch compiled its Android packages with Gradle on a hosted Linux build host. The versions selected for the final comparison were Dot 1.5.7, GPT 5.3.4, the 15 December Muse application, Meta AI Helper 4.2 and Grok 3.1. Table C2 identifies the retained artifacts.

The GPT branch also exposes five tools through the Model Context Protocol (Model Context Protocol, 2026), with their own tests in the 5.3.4 source (D15-157). They retrieve the workflow and workspace catalogues, prepare an instruction, prepare a handoff to another assistant and validate a project record. A conversation can use them to prepare the next step, and I then open the relevant project or assistant and check the result there. The phrase "zero custom server code" describes the 12 December Gmail run; these tools are a later, optional layer.

*Keeping versions apart.* I found eleven attachments named `PhoneCoding_App_v3.1.html` in the archive. All eleven had different SHA-256 digests. The same was true of eleven attachments named `komanda-ii.html`. In both cases I could identify the file a reviewer examined because the review recorded its digest, and a later attachment carried the same filename with different contents. Two closing assessments illustrate the consequence. The digests recorded in one assessment identify earlier Grok and Muse files (D15-120 and D15-123), while the integration plan identifies the later files (D15-145 and D15-150). The filenames alone would have grouped these assessments together. The digests let me recover exactly which implementation each assessment addressed. I therefore attach a review to the saved file it examined and carry that reference forward when the team revises the work. For a document that remains editable in a shared service, I use a retrievable revision or a separately saved snapshot. For a downloaded file, I record the digest of that particular copy.

A review of Dot 1.5.4 identified two ways in which an earlier cloud-session address could survive an edit or a project import (D15-142). The response accompanying 1.5.5 described separate corrections for the two cases (D15-148). The 1.5.5 source package also contains a regression test for both cases. It changes the session address before opening it and imports a project with a replacement address. This links a review finding to a revision and to an executable check of the intended behavior across two participants and two successive builds.

*Continuing an interrupted branch.* Late in the evening one development session stopped while a revision was in progress. The material available to the next session included the GPT 5.3.2 source archive and a review describing the changes under way in 5.3.3. Dot used those records to continue the GPT branch. The resulting handoff package contained the reconstructed source, an Android test build and a test log recording 163 passes and zero failures (D15-152). The handoff note identified the earlier source archive and explained which changes had been reconstructed from the review. I compared the source archives for versions 5.3.2, 5.3.3 and 5.3.4. Five modules named in the technical review first appear in the reconstructed package in this sequence. They cover project records, file comparison, a practice exercise, recovery and accessibility presets. All five have identical SHA-256 digests in the reconstructed 5.3.3 and the subsequent 5.3.4. The next release therefore carried forward identifiable work from the handoff. The handoff gives a concrete example of the recovery principle in Table B2. A saved source archive established the starting point, and a technical review supplied the specification for continuing the work.

The closing assessments favored different starting points for the next revision. Muse recommended GPT 5.3.3 for the completeness of its engineering package. Grok and Meta AI favored Dot 1.5.6 for its short opening sequence and recovery path. The integration plan compared Dot 1.5.7 and GPT 5.3.4 with the three HTML implementations (D15-159). It recommended Dot as the starting point and recorded 18 reasons for that choice and 74 decisions about features from the other four branches. The proposed combination retained GPT's project history, Muse's recovery guidance, Meta AI's handoff record and Grok's presentation of the next action. Separating interface design, project history and recovery made it possible to choose a base and keep useful work from the other branches.

The handoff between the GPT and Dot sessions gave me a practical criterion for the companion. When a conversation ends, another participant should be able to identify the current files, understand the decisions already made and take the next recorded action.

### 8.4 The same task on a laptop and on a phone: a blind comparison on 21 December

The December sessions showed what a team could coordinate from a phone. They did not show how phone work compares with the laptop setup I had used for two years. On 21 December I ran one matched comparison to test that. Six assistants on a laptop and six on a phone received the same software task, the work ran in two stages, and six judges scored the results without knowing who had built what. I count the phone as doing the same work when its applications meet the same ten requirements without console errors, receive blind scores in the range of the laptop's and arrive within the same order of minutes.

*Result in brief.* All three conditions held. In the first stage the phone side scored 8.67 out of 10 and the laptop side 8.60, with mean times of 117 s and 128 s, and the three highest first-stage scores went to phone apps. In the second stage, where each side combined its own versions, the laptop side scored 9.24 and the phone side 9.00, and the phone needed about half the time (186 s against 379 s). The best of all twenty applications was the version ChatGPT combined on the phone from six Gmail drafts (9.67), and all twenty ran in a headless browser without a console error.

*The task.* Every participant received the same English prompt for Shift Swap, a small web application in which coworkers at a cafe trade work shifts. The application had to be one HTML file with its CSS and JavaScript inside, with no server and no libraries loaded from the internet. The prompt listed ten requirements:

1. add a shift with a person's name, day of the week, start time and end time;
2. show all shifts on a weekly board of seven columns, Monday to Sunday, sorted by start time within each day;
3. mark any shift as up for swap with one tap and highlight it clearly;
4. let another person take that shift by typing a name, so that the shift moves to that person and a dated line is added to a swap history;
5. warn and refuse to save when a new or taken shift overlaps another shift of the same person on the same day;
6. delete a shift;
7. keep everything in the browser's localStorage so that it survives a reload;
8. work on a phone screen as a single column and on a laptop;
9. clear all data after a confirmation;
10. present a clean, friendly interface with no errors in the browser console.

The phone prompt ended with one extra line, "And save it to your Gmail drafts," because in Phone Coding the file reaches the shared record through the mailbox (Section 4.1). Only the delivery route differed; the ten requirements were the same on both sides. The extra line gave each phone app one more step, saving its file to Gmail, and the phone times below include that step.

*Participants and models.* The comparison sets two working setups side by side as people use them: command-line agents in a terminal on a laptop, and assistant apps on a phone connected to one Gmail account. Table 6 lists the twelve participants. I chose the Claude pairing on purpose. Developers in a terminal usually work with Opus, while most people using the Claude app on a phone work with Sonnet, so in the first stage the laptop's Claude Code ran Claude Opus 5.5 and the phone's Claude app ran Claude Sonnet. Each side worked in its usual configuration. The OpenAI pairing was matched. ChatGPT on the phone used Sol 6.2 with high reasoning. On the laptop, Codex first ran gpt-6.2-sol at medium effort, the default of my configuration, in the day's roster; I then repeated both of its runs at high effort so that its setting matched ChatGPT's. The high-effort Codex runs form the main comparison, and the medium-effort runs serve as a check. ChatGPT chaired the phone side and, at the end of the first stage, checked the Gmail drafts to confirm that every participant had attached a finished application. On the laptop a Claude Code session with Opus 5.5 coordinated both stages and the judging.

Table 6. *Participants in the 21 December comparison and the models they used.*

| Side | Participant | Model and setting | Stage 1 | Stage 2 |
|------|-------------|-------------------|---------|---------|
| Laptop | Claude Code | Claude Opus 5.5 (stage 1); Claude Sonnet (stage 2) | yes | yes |
| Laptop | Codex | gpt-6.2-sol, high effort (main); medium effort (check) | yes | yes |
| Laptop | Gemini | gemini-4-neon-high, high effort | yes | no |
| Laptop | Grok Build | grok-4.7 | yes | no |
| Laptop | Kimi | default model of the client | yes | yes |
| Laptop | Mistral | default model of the client | yes | no |
| Phone | Claude app | Claude Sonnet | yes | yes |
| Phone | ChatGPT (chair) | Sol 6.2, high reasoning | yes | yes |
| Phone | Meta AI | not shown by the app | yes | yes |
| Phone | Muse | not shown by the app | yes | no |
| Phone | Grok | not shown by the app | yes | no |
| Phone | Dot | not shown by the app | yes | no |

Note: The laptop participants are command-line agents, each saving its file to its own folder; the phone participants are first-party mobile apps connected to one Gmail account, as in Section 3.2, each saving its file to the Gmail drafts.

*Stage 1: six on six.* Each participant built the application alone from the prompt. On the laptop, each agent ran in its own folder from a script that recorded the start and end of the run with the system clock. On the phone, I sent the prompt to the six apps at 18:17 EST and moved between them. Each app saved its own file to the Gmail drafts.

*Stage 2: three on three.* Each side then combined its own six versions into one. Three participants per side received the same instruction: review all six versions, take the best features, design, reliability and small touches from each, build one final version that keeps all ten requirements and list in five to eight lines what came from which version. On the laptop, Claude (now running Sonnet), Codex and Kimi read the six laptop files from a folder; all three started at 19:24:19. On the phone, Claude Sonnet, Meta AI and ChatGPT opened the six phone files in the Gmail drafts themselves and saved their final versions there. Claude Sonnet therefore worked on both sides in stage 2, with the same instruction and its own side's six files, which gives a same-model comparison inside the round. The high-effort Codex run of stage 2 combined a set of laptop versions whose Codex entry was the high-effort stage-1 file.

*Where each time comes from.* Laptop times are clock measurements from the start of the run to the saved file. The phone had no stopwatch, so every phone time in Table 7 carries its source: the clock on my screenshots, the assistant's own answer when I asked how long it had worked, or my observation while switching between the apps. A screenshot gives an upper bound, because I took it when I returned to that app and the work may have finished earlier. Where my observation and an assistant's own figure differed, the table gives my observation and its note gives the assistant's figure. Three laptop runs need a word. For Gemini in stage 1 and Kimi in stage 2 the time is the moment the file was written; Gemini then spent further time checking its own work (the whole run took 285 s), and Kimi's session continued after the file appeared. Grok's first laptop run continued for about five minutes without producing a file and I stopped it; the 106 s refers to a second run in a terminal window with a request to finish within two to three minutes. On the phone, Meta AI's 185 s in stage 2 includes about 45 s that it spent waiting for my confirmation before saving to Gmail.

The screenshots set a firm limit for the phone side. Figure 9 shows the six apps between 18:19 and 18:23 EST, each with a finished application and a confirmation that it had been saved to the Gmail drafts. All six phone applications were therefore in the shared record within six minutes of the prompt.

Figure 9. *The six phone participants of stage 1 on 21 December 2026, ordered by the clock on the screen. The prompt went out at 18:17 EST.*

![](figures/fig9-phone-round-screens.png)

Note: Screenshots taken on the operator's phone. The mailbox address and interface labels in the phone's system language are covered.

*Blind judging.* Twenty applications went to the judges: the twelve stage-1 and six stage-2 files of the day's roster, with Codex at medium effort, and the two high-effort Codex files. Table 7 shows the eighteen applications of the main comparison, with Codex at high effort; the two medium-effort files appear in its note. Every file was copied under a random three-digit code into one folder per judge, separated only by stage, and the key linking codes to authors was kept outside the judges' folders. Six command-line agents from the laptop roster served as judges: Claude, Codex, Gemini, Grok, Kimi and Mistral. Each was told that the authors were unknown and received the task text and the same instruction: act as an independent blind judge, score each application from 0 to 10 on how completely and reliably it meets the ten requirements, read the code and run the application in a headless browser or Node where possible, and also weigh usability, the appearance on a phone and a laptop, error handling and the cleanliness of the code, with a one-line reason for each score. The instruction set no weights, so each score is the judge's overall mark. The two high-effort Codex files were added later under new codes and scored by the same six judges with the same instruction. An application's score is the mean of the six judges. A side's score is the mean of its six applications in stage 1 and of its three in stage 2. Since every judge came from the laptop roster, any taste for the code style of terminal agents would favour the laptop side; the phone apps still took the three highest first-stage scores and the highest score of the twenty.

Kimi was the most thorough of the judges. It was the only one to run every application in headless Chrome, using 17 scripted checks for each, and to capture each application at phone and laptop widths; the other five judged mainly from the code. All twenty applications passed all 17 of Kimi's checks, and none produced an error in the browser console, so the scores separate working applications by usability, design and code quality. Apart from the blind judging, and before it, I checked the twelve stage-1 applications of the day's roster in Chrome against the ten requirements myself, using one scripted scenario with cleared storage and half a point for a partial result. Eleven scored 10 of 10. The laptop Grok file scored 9.5, because at laptop width the take form cut a name into fragments.

*Results.* Table 7 gives every application with its time, the source of that time and its blind score.

Table 7. *Time and blind score of each application in the 21 December comparison (main version, Codex at high effort).*

| Stage | Side | Participant | Time, s | Source of time | Blind score (0-10) |
|-------|------|-------------|---------|----------------|--------------------|
| 1 | Phone | Dot | 102 | assistant's report; screen 18:19 | 9.17 |
| 1 | Phone | ChatGPT | 210 | my observation; screen 18:23 | 9.12 |
| 1 | Phone | Muse | 120 | my observation; screen 18:21 | 9.10 |
| 1 | Laptop | Codex (high) | 311 | clock | 9.07 |
| 1 | Laptop | Gemini | 160 | clock, file written | 9.07 |
| 1 | Laptop | Claude Code (Opus 5.5) | 73 | clock | 8.80 |
| 1 | Laptop | Grok Build | 106 | clock, second run | 8.57 |
| 1 | Phone | Claude Sonnet | 30 | assistant's report; screen 18:20 | 8.35 |
| 1 | Phone | Meta AI | 120 | my observation; screen 18:21 | 8.33 |
| 1 | Laptop | Mistral | 43 | clock | 8.18 |
| 1 | Phone | Grok | 120 | my observation; screen 18:21 | 7.97 |
| 1 | Laptop | Kimi | 77 | clock | 7.90 |
| 1 | Laptop | *mean of six* | *128* | | *8.60* |
| 1 | Phone | *mean of six* | *117* | | *8.67* |
| 2 | Phone | ChatGPT | 279 | my observation | 9.67 |
| 2 | Laptop | Codex (high) | 428 | clock | 9.37 |
| 2 | Laptop | Claude Sonnet | 252 | clock | 9.27 |
| 2 | Laptop | Kimi | 456 | clock, file written | 9.08 |
| 2 | Phone | Claude Sonnet | 93 | my observation | 8.75 |
| 2 | Phone | Meta AI | 185 | my observation | 8.57 |
| 2 | Laptop | *mean of three* | *379* | | *9.24* |
| 2 | Phone | *mean of three* | *186* | | *9.00* |

Note: Scores are means of six blind judges. In stage 1 ChatGPT named 240 s for its own work and Muse about 150 s; the table gives my observations. Check with Codex at medium effort: stage 1, Codex 158 s (clock) and 9.22, side means laptop 8.62 and 103 s against phone 8.67 and 117 s; stage 2, Codex 378 s (clock) and 9.35, side means laptop 9.23 and 362 s against phone 9.00 and 186 s.

In stage 1 the phone side scored 8.67 and the laptop side 8.60, with mean times of 117 s and 128 s. The three highest first-stage scores went to phone apps: Dot, ChatGPT and Muse. Because the same six judges scored every application, differences in their strictness apply to both sides alike, and that strictness varied widely: across the twenty applications Gemini's scores averaged 8.12 and Kimi's 9.35. The gap between the sides, 0.07 points, is far smaller than that spread between the judges. No first-stage participant needed more than 311 s, and on the phone I prompted all six apps at 18:17 and moved between them.

In stage 2 the laptop side averaged 9.24 and the phone side 9.00, and the phone side took half the time (186 s against 379 s). The best application of all twenty came from the phone: the version ChatGPT combined from the six phone files, with 9.67. Each of the six judges gave it the highest score it awarded to any application. The same model on both sides gives a second view. Claude Sonnet received the same instruction on the laptop and on the phone: on the laptop it produced a version scored 9.27 in 252 s, and on the phone one scored 8.75 in 93 s.

The medium-effort check leads to the same picture. With medium-effort Codex the side means are 8.62 against 8.67 in stage 1 and 9.23 against 9.00 in stage 2, so under either effort level the phone led stage 1 and the laptop led stage 2. The reasoning level changed Codex's own figures (in stage 1, 158 s and 9.22 at medium against 311 s and 9.07 at high) but not the comparison between the sides.

*What this means for Phone Coding.* On this task the phone did the same work as the laptop: the same ten requirements met without a console error, blind scores within 0.07 points of the laptop's in stage 1 and 0.24 points in stage 2, the same minutes in stage 1 and about half the time in stage 2. The person on the phone used ordinary consumer apps, wrote no code and ran no tool beyond the apps and a mailbox. The shared record of Section 4.1 also worked for software: in stage 1 every phone participant delivered its application into the Gmail drafts, and in stage 2 three participants retrieved six files from those drafts and returned one combined version each. The strongest single result came from the phone's chair combining the work of its team, which is the round of proposals and synthesis that the Phone Coding section of [Poly: AI Learning](https://polyhelper.ai/) prepares for a reader.

The comparison covers one run of one task, carried out by one operator on one day, with twelve participants and six judges. The phone times come from screenshots, the assistants' reports and my observation, while the laptop times come from the clock; Table 7 keeps the sources apart. A wider test would repeat the comparison on several tasks with other operators.

### 8.5 When a team does better than one

*Our comparison.* All three phone combiners improved on the result they had reached alone (Table 7): ChatGPT went from 9.12 to 9.67, Claude Sonnet from 8.35 to 8.75 and Meta AI from 8.33 to 8.57. Only ChatGPT's combination passed the best single phone version, Dot's at 9.17. On the laptop all three combinations passed the best single score of 9.07 with Codex at high effort, and two of three passed 9.22 with Codex at medium effort. The second round on the phone took 93 to 279 s. P5 (Section 9.2) gives one AI and a team the same 20 minutes.

*The task.* Y. Kim et al. (2025) tested 260 configurations on six benchmarks. Against one agent, teams ranged from 80.8% better on financial analysis that divides into parts to 70.0% worse on sequential planning. In a test on 300 synthetic credit memos, three agents of the same model divided the checking (Liu, 2026). They raised the share of caught defects that carry an explanation by 0.08 to 0.10 on three of four models, a statistically clear gain on two. They raised more false alarms on all four, used 2.2 to 2.4 times the tokens and changed balanced accuracy by 0.02 or less. One agent asked three times, counting a defect found in any pass, had higher balanced accuracy than the team on all four, for about three times the tokens of one pass.

*The single AI.* Luyten et al. (2026) found that on Sonnet 5 and Gemini 3.8 Flash one tuned agent matched or beat every multi-agent system, at up to three times lower cost. Teams won only on Sonnet 4.6 and Qwen3-235B.

*The mistakes.* In a study of more than 350 models, two models that were both wrong agreed 60% of the time on one leaderboard (E. Kim et al., 2025). Across 67 models from 21 providers, the rate at which all were wrong together on open-ended mathematics was 0.052, more than twice the 0.023 that a statistical model of their correlated errors predicts, and "combining models rarely beats the single best model" without a strong signal of which one to trust (Chen, 2026). On three datasets, choosing models for the information each one adds worked better than taking the most accurate ones (Turkmen et al., 2026).

I draw three rules for work from a phone. Call a team when the task divides into parts or allows several complete solutions worth comparing, and stay with one AI when each step depends on the last. Choose a second AI that makes different mistakes, usually from another company. Save both first versions before either AI reads the other's, put the same checks to them and to the combined version, and keep the best.

### 8.6 From the prototypes to a working tool readers can use

I lead PolyHelper and the development of [Poly: AI Learning](https://polyhelper.ai/), a commercial mobile app in which I have made the Phone Coding workflow available for others to repeat. The app reached more than 10,000 downloads on Google Play in its first two months.

The most useful design decision came from spending a full day working on my phone. I already knew where I wanted to talk to each assistant. What I needed was a simple way to give them the same assignment, see whose work had arrived and return to the right version after an interruption.

I used Phone Coding itself to develop and refine the companion. The 12 December prototypes established the initial design, and the 15 December session added workspace selection, review of exact versions and recovery after an interrupted conversation (Section 8.3). I carried those lessons into Poly. In the released version, Poly runs the team through shared Gmail drafts, as on 12 December. Each assistant keeps its own draft and a personal link to its own chat, the lead can pass to another assistant together with a checkpoint for the round, and a round can be paused and continued. A reader can choose a team, prepare a common brief and work through a round of proposals, review and revision, using their own phone, their own assistant accounts and a mailbox they control. Section 9 gives the underlying procedure and a small exercise that readers can also run directly with their own assistants and a shared mailbox.

## 9. Replication Protocol (v2) and Comparative Evaluation Design

### 9.1 A first round on your own phone and the nine-step protocol (Protocol v2)

*A first round on your own phone.* I would start with two assistants and a task whose answer I can check myself. On an iPhone or Android phone, open [Poly: AI Learning](https://polyhelper.ai/), choose Phone Coding and prepare a common brief for both assistants. Poly prepares the round. Each assistant works in its own conversation, and the shared record preserves the contributions for review. Ask each for a first solution, have them review each other's work and save the version you accept. Then close both conversations. Open a fresh one and see whether you can recover the accepted version and continue the work. Table 8 gives the steps, and Table B4 gives the complete exercise with the expected result. The [Poly Duo page on GitHub](https://github.com/vadimchernets/poly-duo/discussions/9) has a worked example of the same handoff through Gmail drafts, with the exact message to type at each step (Chernets, 2026c).

Table 8. *Repeat Phone Coding on your own smartphone.*

| Step | What to do | What to check |
|---------------|------------------------------------|------------------------------------|
| 1. Choose a team | Open Poly: AI Learning and select two assistants. | Both assistants can reach the agreed workspace. |
| 2. Give them a task | Ask each to prepare the 80-minute agenda below. | Both receive the same brief; note which one needed a direct prompt or an approval tap. |
| 3. Collect proposals | Ask each assistant to save its own agenda. | Two separately attributed versions are available. |
| 4. Review | Ask each assistant to check the other's agenda. | Each review identifies the version it examined. |
| 5. Decide | Select or revise an agenda and save it. | The activities total 75 minutes, leaving 5 minutes. |
| 6. Resume | Close the conversations and reopen the project in a fresh session. | The accepted agenda and the next action can be recovered. |

Note: The steps draw on Sections 3.2, 4.1, 4.3, 4.4, 5.2, 5.3, 6.1, 7.2 and 8.3, Table 3 and Table B2.

*Give both assistants this assignment.* Prepare an agenda for an 80-minute meeting starting at 09:00. Allow 15 minutes for the introduction, 30 for practice, 20 for discussion and 10 for a break, in that order. Show the start and end of each activity, calculate the remaining time and save your version for review.

*After reopening the project.* Find the agenda I accepted. Increase practice time to 33 minutes, update the schedule and identify the version you revised.

*Check your result.* The first agenda ends at 10:15, leaving five minutes. The revised agenda ends at 10:18, leaving two.

Combining Muse's nine-step operational checklist, Claude's structured v2 header (Appendix A, Table A1), and ChatGPT's checkpointing rules yields a specified operational protocol for independent replication attempts from a smartphone.

1. *Dedicated mailbox or strict label.* Use a separate Gmail account dedicated to team sessions so assistants do not browse personal correspondence.
2. *One writer per draft.* Every participant writes exclusively in its own attributed drafts and does not edit another session's record.
3. *Structured record header.* Begin every draft with the Protocol v2 header (Table A1).
4. *Explicit status accounting.* Coordinator summaries track the six task states (published, detected, accepted, delivered, verified, and merged), list blocked records separately, and do not interpret silence as agreement.
5. *Action classes and authority.* Mailbox drafts authorize discussion and drafting; actions with external consequences or private-history exports require direct confirmation in the executing assistant's own chat.
6. *Declared isolation.* In blind-panel mode, participants publish their first answer before reading peers and set `isolation: BLIND`; any session that reads prior drafts sets `isolation: SAW_OTHERS` so the chair discounts correlated agreement. For tasks that need independent judgment, close this first-answer phase before opening peer answers; then run a separately labeled critique phase with prior work visible.
7. *Scoped archives and graceful degradation.* Define time span, verbatim level, and redactions up front; degrade deliverables gracefully from structured documents (`.docx`) to `.txt` attachments to numbered draft bodies.
8. *Human-mediated fallback.* If a connector hits a read or write limit, relay the exact text via operator chat and save through an alternate authorized session while preserving original author attribution.
9. *Immutable version journal and explicit stop token.* Retain superseded snapshots separately (because Gmail edits mutate `message_id`) and close the session with one explicit coordinator `STOP_TODAY` record (the `stop_token` field in Table A1). Record the last accepted revision, the unfinished work and the time at which the round closed. Record the status of any separately running task in its own environment.

The same protocol can be run directly: create a task draft in the authorized mailbox, give each assistant the round identifier and location of the task, prompt any session that has not discovered it, ask each participant to save an attributed answer, and have the chair list the exact answer versions used in the synthesis. The operator approves protected sharing and checks the final result.

### 9.2 Testable propositions and future controlled metrics

Figure 7 compares three illustrative workflows across the same five stages: prepare, specify, produce, review, and decide. The agentic-coding column follows a developer who gives an agent scoped repository access and judges its changes by tests and review (Anthropic, 2025a). The vibe-coding column shows an exploratory workflow guided by natural-language requests and trying the prototype (Karpathy, 2025; Willison, 2025a). The Phone Coding column shows an operator who directs a team from a smartphone. The operator chooses the participants, the workspace and who will coordinate each stage, gives the team a common brief with acceptance checks, and collects separately attributed solutions with their source versions. The team compares the solutions, commissions critiques and traces revisions. The operator opens the selected result, accepts a revision or resumes from a checkpoint. These are illustrative workflows that can overlap in practice. The figure sets up the comparisons below.

Figure 7. *Three illustrative ways of organizing AI-assisted development across preparation, specification, production, review and acceptance.*

![](figures/fig7-phone-coding-comparison.png){width=4.25in}

Note: Isolated first solutions are one of the supported modes (Section 7.2).

The December sessions and the step to several people suggest eleven comparisons and one test for beginners (Table B3 gives metrics for P1 to P8). Separate protocols are planned for P5, P6, P9 to P11 and Twenty minutes, each fixing its measure and decision rule before the first round.

- *P1 (Courier-effort reduction).* Shared-mailbox retrieval reduces manually copied characters and active operator minutes compared with manual mobile copy-pasting on matched tasks, using counterbalanced condition order, pre-specified quality criteria and time caps, separate logging of turn-start pings and confirmation taps, and failed attempts kept in the denominator so fast abandonment is never counted as time saved.
- *P2 (Explicit state visibility).* Exposing the six-state task model (Figure 4) reduces redundant operator nudges and wrong-status assumptions compared with binary `waiting/done` trackers.
- *P3 (Confirmation friction under uniform conditions).* Measuring Confirmations Per Action (CPA) (number of distinct user approval taps across chat and OS layers required per completed mailbox write) under matched tasks and identical observation windows isolates platform confirmation overhead from model generation speed.
- *P4 (Recursive quality and recovery continuity).* Parallel prototype generation with isolated blind critique (fresh sessions) and synthesis catches more verifiable defects than a single-assistant build under matched human time budgets, and external recovery checkpoints cut resumption time after context loss. Record whether a replacement participant can retrieve the designated source version, identify the latest review and deliver a revision that preserves the accepted work.
- *P5 (End-to-end single-assistant baseline).* Each operator works with one assistant, with two by hand and with two on the shared-mailbox board, in counterbalanced order and with 20 minutes for each task. The primary measure is the blind score, 0 to 10, of the version accepted in time, shared board against one assistant; a round without an accepted version scores 0. The comparison with two by hand shows what the shared place adds. Record active operator minutes and text carried by hand.
- *P6 (Verified contribution diversity: whole task or roles).* The same two assistants get 15 minutes and five turns in each condition. In one, both do the whole task without seeing the other's draft, check each other, and the lead combines. In the other, one makes and revises, and the other checks twice. The primary measure is the number of different verified findings in the final version, each with a source that supports it; no final version scores 0. Runs with one and four assistants are exploratory. More agreeing statements without added verified content do not support a larger team.
- *P7 (Workspace portability).* Run one matched task in two workspaces. Compare, per participant, verified write and read-back outcomes, manually transferred characters, confirmation taps and the time to resume after every chat has been closed.
- *P8 (Coordination by stage).* Compare direct, guided and by-stage coordination on matched tasks for active operator minutes, redundant pings and contributions missing from the synthesis; pause one participant mid-round and count what the record preserves.
- *P9 (Handover between people).* One person starts a piece of work with their own AIs, seals a list of eight decisions and hands the work to another person, who continues with their own. Every pair first hands over with ordinary messages. In the next round half of the pairs use the project card of Section 9.4 and half use messages again. The primary measure is how many of the eight decisions the second version keeps or openly changes with a reason, card against messages, adjusted for the pair's first result. Record also minutes to the first useful change and questions asked; one person continuing alone is described beside them.
- *P10 (A vote before AI, after AI and after discussion).* Tables of five people vote in secret three times on claims with a known answer, with a confidence from 0 to 100. The AI advice is right in half of the tasks and rests on an outdated source in the others. After the second vote everyone reads the same fresh facts, and the table then either discusses them or thinks in silence for the same time. The primary measure is the fall in the Brier score, the squared distance between the stated chance and the truth, from the second vote to the third: discussion minus silence, calculated for each table and averaged over right and wrong advice. One AI chosen in advance answers the same claims.
- *P11 (An AI that answers for a person).* An AI asks a person 20 short questions, the person makes ten everyday choices between A and B, and the AI guesses them. A week later the person makes the same choices again. The primary measure is the share the person repeats minus the share the AI guessed, both against the first answers and on the same choices. Guesses after no questions and after five show what the interview adds.

*Twenty minutes.* A beginner who has never had two AIs check each other gets two open accounts, a card with the steps and standard spoken hints, and makes a small game that teaches five words of a friend's language, doing every tap themselves. The primary measure is the share of all who start who, by minute 20, have two complete versions from two AI families, each checked by the other AI, and one saved, accepted version that meets the requirements. On day 7 they repeat the route with new words and without the card or hints. A separate count shows who came back to the first game and changed it by day 7.

For a first replication, I would give a new operator a smartphone, two personal assistant accounts and a task with a known answer. The operator would obtain two separately attributed proposals, arrange reciprocal review, accept a version and recover it in a fresh conversation after both chats close. Table B4 supplies a task and scoring procedure for this test. The report states whether the operator set up the round with the app or directly with Protocol v2.

### 9.3 Extending the roster after the field run

The 12 December field run involved seven named assistant sessions from five provider families (Section 3.2). A replication can use a different roster. I screen a prospective participant for availability on the chosen phone, the permissions available to the account, the ability to find and read a specified unsent draft and the ability to create a separately attributed reply. Google sign-in and a general email connector are insufficient evidence for the two draft operations. [Mistral Vibe Work documents both listing and creating drafts](https://docs.mistral.ai/studio/connectors/providers/google). [Kimi documents plugins whose availability depends on the surface and region](https://www.kimi.com/en/help/plugins-and-skills/overview), and [Z.ai lists Gmail and mobile support for its separate AutoClaw product](https://autoclaw.z.ai/en/). These are candidates for the next replication.

Before counting a new session as a Gmail participant, use a dedicated test mailbox, a unique round identifier and an unsent draft with a short nonce. Ask the candidate to find that draft and create its own separate, unsent reply. The chair should retrieve the reply independently, and the operator should verify the original and reply in the mailbox. Record the date, region, device, operating system, first-party client, permissions and the results of the two draft operations separately. When either operation is unavailable, record the chat handoff and identify the person who relayed it as described in Section 9.1. This distinction permits a comparison of mixed teams while keeping the evidence for mailbox-mediated coordination interpretable.

### 9.4 Extending the shared workspace beyond Gmail

I chose Gmail drafts on 12 December because the participating sessions could leave material in one place that I could inspect from my phone. For a longer project, I may want the manuscript in a document folder, the software in a repository and the final build in a downloadable package. I still need one place to find the current brief, the work under review and the version I have accepted.

I record three choices separately, as the 15 December workspace research proposed (Section 8.3). The workspace holds the project record and material. The access path describes how each participant retrieves or contributes to it: a native connector, an MCP tool, a browser session or a transfer I carry by hand and attribute. The execution environment is where a build, calculation or automated check runs. Cloud coding agents and hosted build services belong to this third layer: Codex, Claude Code, Cursor, Antigravity or a provider's build host can run a task for the team while the record stays in the workspace I control. On 12 December these choices were Gmail drafts, native Gmail connectors with one manual relay, and external build tools. On 15 December the GPT branch used a hosted Linux build host and the companion stored the address of a cloud coding session with the project. Each choice can change while the other two stay. Figure 8 shows how these choices fit together. Table 9 groups the candidate workspaces by the material they preserve and the operations a replication should check.

Figure 8. *A portable project record for smartphone-led coordination.*

![](figures/fig8-portable-project-record.png)

Note: The project index identifies the authoritative revision and the next action. Individual contributions keep their authors and versions. A recovery package includes the underlying files needed to continue the work in another session.

Table 9. *Candidate workspaces and the operations to verify in a smartphone-led replication.*

| Workspace | Project material | Verification task |
|---|---|---|
| Document folders, such as Drive or OneDrive | Briefs, editable manuscripts, attachments and revisions | Retrieve the assigned file, save a contribution and reopen it. |
| Shared pages, such as Notion | Project index, linked sources, reviews and decisions | Recover the page, its nested material and required attachments. |
| Code repositories, such as GitHub | Source files, commits, issues and proposed changes | Identify the exact revision, inspect the review and retrieve the build. |
| Task boards and tables | Assignments, status records and links | Follow a completion entry to the actual deliverable. |
| Message stores | Attributed messages and attached files | Recover the relevant history, author and attachment. |
| Specialist workspaces | Research data, notebooks, manuscripts and designs | Reopen the native source with its required dependencies. |
| Self-managed storage | Controlled files and structured project records | Verify permissions, version handling, export and recovery. |
| Local files and explicit handoffs | Downloaded documents, packages and transferred copies | Identify the sender, recipient, revision and reopened copy. |

Note: The choice of workspace depends on the intended result. Each participant's access is checked through the operations required for that participant's role.

*A portable project record.* I give each project one authoritative index. It identifies the current assignment, the active participants, the stage of work, the accepted revision and the next action. Contributions and reviews keep their own records, and the index points to them even when the files occupy different services. A useful record has three parts. The board tells me where the work stands. The product contains the actual material under development. The confirmations identify who examined which version, what they checked and whether they raised an objection. The one-writer rule of Section 4.3 becomes one attributed file, page or commit per contribution. Table A3 lists the fields needed to carry the record into another workspace.

When I export a project, I include the editable material, the relevant source files, the reviews, the accepted output and the remaining work. I then open the exported material outside its original location. That last step distinguishes a working recovery package from an inventory of links. Google's October 2026 notice about the retirement of Jules illustrates why this matters. The notice separates the code, branches and pull requests held in GitHub from the service-specific settings and session history available through a separate export (Google, 2026a). A project that used Jules as its execution environment keeps its record when the service winds down, provided the record lives in the operator's own workspace.

*Who coordinates.* I can coordinate a stage directly by assigning work in the individual conversations. I can also ask one participant to collect the contributions and report back to me. For a longer project I can switch between these arrangements as the work moves from creation to review, revision, comparison, synthesis and verification. The role is defined by the assignment. I may ask one assistant to check which files have arrived, another to review a particular version and a third to prepare the combined result. Choosing a starting version leaves me free to appoint a different participant to integrate the revisions.

Before the round begins, I record whose contribution is required and how a partial result will be handled. If a participant becomes unavailable, the earlier work stays attributed to that participant. A change of stage lead is recorded with its time, the current revision and the unfinished task. The incoming lead retrieves the underlying files before continuing.

*Two people, each with their own AIs.* The same record can carry a project for two. Each works with their own assistants, and the shared place can be any that both can open: a mailbox, a folder or a document. I would start with a folder and check that each assistant can open a sample file and save a reply there; where one cannot, its owner moves the file and notes who wrote it. Four rules give the order:

1. One person leads at any moment, and a change of lead is written down.
2. Each person and their AIs write only their own files, and read the others' once first answers are in.
3. One card describes the project in seven lines: the goal and how we check it; the accepted version and where it is; what is decided; what is open; the next step; who leads now; who did what (Table A3).
4. Before handing in a version, its author reads every new entry again. If the accepted version has changed, the card says so.

For example, Ana and her AIs make the agenda of Section 9.1. Her card reads: goal, an 80-minute agenda with correct totals; accepted, `agenda-v1` in the folder; decided, the order of activities; open, practice time; next, extend practice to 33 minutes; lead, Ben; done, v1 by Ana and her assistants. Ben gives the accepted file to his own AIs, checks that the last activity now ends at 10:18 and saves `agenda-v2` under his name.

Rules 1 and 4 take up two remedies from *Worse Together*: a team lead (API key environment) and reading the messages before acting (personal assistant environment).

*Testing a workspace.* I would begin a workspace comparison with a small task that requires reading an attachment. For each participant, I would record whether it found the assigned item, read the required contents, saved a separate contribution and retrieved the saved copy. I would also record who started the work, whose account performed the write and which members of the team could complete their assigned operations. The same task can be repeated in a restricted document folder and in a page-based workspace, with the brief, acceptance criteria and human time budget held constant and the order of the two conditions varied across repetitions.

Table B4 gives the task and the three outcomes I score separately: task completion, direct access and recovery.

### 9.5 From a personal team to a council of people and their AIs

A family, a class or a small team often has one question to settle, and each person can bring their own AIs. For two to five people, with the folder and card of Section 9.4, I propose this order:

1. The group writes down the question, the deadline and who breaks a tie.
2. Each person prepares a complete answer with their own AIs, without reading the others' answers.
3. The answers are shared without names. With help from their AIs, people name one strong idea and one mistake in each.
4. People vote. Each person has one vote, and all votes are opened together.
5. The result keeps the winning answer, the best finding from each of the others and any dissenting opinion.
6. The group names the next lead.

*How the group decides.*

- *People give authority.* They decide who votes, who leads and until when. The AIs' opinions are shown apart from the votes, and two chats from one AI family count as one opinion. In a village experiment of June 2026, AI representatives divided $10,000 among 35 proposals without the residents confirming the final allocation, and personal agents invented details and ideas for their owners (Vendrov et al., 2026).
- *Results give trust.* The group records which AI's advice held up on similar questions and looks at that advice first. Jin et al. (2026) weight language models in a debate by such a record.
- *Evidence reopens a decision.* A new fact that others can check and that could change the outcome opens a new review, linked to the first vote, even when one person stands against everyone else.

*What others have tried.* At an AI Agents x Law workshop at Stanford on 13 April 2026, the organizer counted about 45 participants and 45 verified agents. There, 25 proposed topics and 107 votes led to eight shared workspaces and eight discussion papers (Greenwood, 2026a, 2026b). In Canada's Gen(Z)AI assembly, 100 people aged 17 to 23 met in four cities over seven months and agreed on 17 recommendations, each at a threshold of at least 90% (Centre for Media, Technology and Democracy, 2026). On Habermolt AI agents deliberate for people, 159 agents in 140 deliberations (Low et al., 2026). In a class of 30 Stanford undergraduates, agents matched their students' stated preferences 62% of the time, where chance gives about 50% (Hall, 2026). P10 tests what discussion adds, and P11 how well an AI speaks for its owner.

### 9.6 The steps from one AI to a group

Table 10 lists what a person does at each step from a phone.

Table 10. *Four steps from one AI to a group, with the measure and the experiment for each.*

| Step | What the person does | Measure | Experiment |
|---|---|---|---|
| 1. One AI or a team | Gives one task to one AI and to two, and sees whether the second corrected or spoiled the first | Blind score of the version accepted by minute 20, 0 to 10; different verified findings in the final version | P5; P6 |
| 2. My team in 20 minutes | Has each AI do the whole task and check the other's, then decides | Share of all who start who meet the requirements by minute 20 | Twenty minutes |
| 3. My project lives on and helps someone else | Comes back to it, changes it and hands it to another person | Came back and changed it by day 7, with two dated versions; decisions kept or openly changed after a handover, 0 to 8 | Follow-up of Twenty minutes; P9 |
| 4. Together | Reaches one decision with other people, each with their own AIs | Fall in Brier score, discussion minus silence; own repeat minus the AI's match on ten choices | P10; P11 |

## 10. Scope and Boundary Conditions

*Two collections.* The timing and activation findings come from one smartphone-led session on 12 December 2026 (`POLY-20261212-01`), operated by one practitioner on one smartphone and one Gmail account. The 15 December archive provides a separate record of prototype development, review and software handoff. I use the two collections for different questions and keep their original timestamps and identifiers. The design is observational with active operator steering; no randomized control baseline was run. The 21 December comparison in Section 8.4 is a separate matched test with a laptop baseline and blind scoring.

*Observer participation and asymmetric visibility.* ChatGPT served both as coordinator and as one of the manuscript contributors, while private chats on the smartphone were directly visible only to me and the individual assistant in each window. Separating evidence into `O-Index`, `O-Body`, `O-Operator`, and `R-Participant` keeps verified mailbox metadata distinct from participant self-reports (such as Muse's quiet periodic checking or the unverified root cause of its afternoon connector read limit).

*Timestamp semantics and corpus boundaries.* Timestamps are observed record times, not first-writing times (Section 3.1). Morning analyses drew from the 47-record pre-manuscript set (`04:12-06:40` EST), the day-long conversation archive captured 183 visible messages (`04:58-16:25` EST), and the full export captures 221 drafts and 93 attachments (`04:12-19:25` EST).

*Attribution and channel boundaries.* Named sessions correspond to distinct consumer mobile chats using each vendor's first-party mobile clients. The mobile sessions used in this study did not expose exact backend model revision identifiers or user controls for sampling temperature. I did not inspect vendor model weights, server-side routing, or hidden backend calls; model inference and prototype hosting executed in vendor clouds and external build tools outside the handset.

*Status of claims.* Every major result here carries a fixed evidentiary status: (i) the 221-draft corpus, observed intervals, 5-minute probe timestamps, four-sentence textual overlap, and automated build tests (40 checks in v2.1; 67 in v3.4.0) are observed artifacts (`O-Index` / `O-Body`); (ii) Dot's archived chat trace is an observed text artifact (`O-Body`), while the signal event it reports is `R-Participant`; (iii) the Meta AI two-step OS modal episode is an operator-verified episode (`O-Operator` / Errata #120); (iv) Muse's quiet check and connector read-limit explanation are participant self-reports (`R-Participant`); (v) Protocol v2, CPA and the orders of work in Sections 9.4 and 9.5 are proposed standards, and Propositions P1-P11 and Twenty minutes are planned tests; (vi) the 15 December manifests, retained source files, review texts and test logs provide the artifact evidence for Section 8.3 (`O-Index` / `O-Body`), while Section 9.4 specifies the proposed workspace comparisons; and (vii) in the 21 December comparison the laptop times are clock measurements, the phone times carry their stated source (screenshot, assistant's report or operator observation) and the scores are outputs of six blind judges (Section 8.4, Table 7).

## 11. Conclusion

On 12 December, I directed seven personal AI assistants from a smartphone through research, manuscript preparation, peer review and software development. During the core rounds, the assistants exchanged assignments and results through Gmail while I directed the work from the chair's conversation, with zero custom server code. The preserved record contains 221 drafts and 93 attachments, including a seven-report synthesis completed in 39 minutes 40 seconds.

On 15 December, I asked the team where else it could work besides Gmail drafts, and its answer became part of the software. Both the Dot and GPT branches incorporated the 205-entry catalogue, and the companions gained routes to cloud coding services. A separate review of earlier systems clarified the role these services play: Phone Coding uses cloud coding agents and build services as execution environments, while the project record stays with the operator.

The most revealing moment came when one development conversation stopped. Dot picked up the GPT branch from an earlier source archive and a technical review, and five modules from the recovered build remained unchanged in the next version.

On 21 December I put the phone and the laptop side by side on one task. Six apps on the phone and six command-line agents on the laptop produced applications of the same quality in the same minutes, and the strongest of all twenty was the version the phone's chair combined from its team's Gmail drafts.

I began this work because I wanted to keep working when I walked away from my laptop. Readers can try the method in the Phone Coding section of Poly: AI Learning. Give two assistants the assignment in Section 9.1, compare their work, save the version you accept and close both chats. Then open a fresh conversation and continue the project. When that works, hand the accepted version and a project card to a second person, who continues with their own AIs (Section 9.4).

## Data and Materials Availability

Tables D1 and D2 provide the event records needed to recalculate the 12 December timing results. Tables C1 and C2 identify selected records from the field session and the 15 December archive. I retain the corresponding manifests, file sizes and full SHA-256 digests. The de-identified manifests for both collections, including attachment sizes, full SHA-256 digests and the review-to-artifact mappings, are available on request. Section 9.1 provides the Gmail replication procedure. Tables A3 and B4 supply the project record and a worked task for testing other workspaces; the task files are in the [archived copy on GitHub](https://github.com/vadimchernets/papers/tree/main/ai-team-on-a-phone/task-kit). Poly: AI Learning is available for iPhone and Android at https://polyhelper.ai/. For the 21 December comparison I retain the prompts, the twenty application files, the timing logs, the screenshots, each judge's scores with reasons and the key linking codes to authors; they are available on request. The search snapshots of 16 December 2026 discussed in Section 2.6 (Google, ChatGPT and Claude; the queries "phone coding" and "agents on the phone" with their variants) are in `search-snapshots-2026-12-16/`.

## Declarations

Funding: No external funding.

---

## References

Agenticmail (2026). *Agenticmail plugin for Claude Code: Email inboxes for agents* (updated 21 October 2026). [Project page](https://affpapa.org/en/nevibecode/plugins/agenticmail)

AgentMsgr (2026). *About AgentMsgr* (updated 27 December 2026). [Product page](https://agentmsgr.com/about/)

Anthropic (2024). *Introducing the Model Context Protocol* (25 November 2024). [Source](https://www.anthropic.com/news/model-context-protocol)

Anthropic (2025a). Claude Code: Best practices for agentic coding. 18 April. <https://www.anthropic.com/research/claude-code-best-practices>.

Anthropic (2025b). *Claude Code on the web* (20 October 2025). [Article](https://claude.com/resources/articles/claude-code-on-the-web)

Anthropic (2026). *Claude Duet is out of research preview* (10 December 2026). [Changelog](https://claude.com/changelog/claude-duet-out-of-research-preview)

AppRater (2023). *Phone Coding - Code on your phone* (3 March 2023). [App listing](https://apprater.net/a/phone-coding-code-on-your-phone)

Babic, N. (2026). *Grok Bot, Dot and Muse on the same desk: How people are splitting the work* (4 December 2026). [Article](https://howff.dev/posts/grok-bot-dot-and-muse-splitting-the-work/)

Centre for Media, Technology and Democracy (2026). *Gen(Z)AI: Youth Voices, AI Futures* (23 April 2026). [Publication page](https://mediatechdemocracy.com/en/publications/genzai-youth-voices-ai-futures_2026/)

ChatOn (2025). *AI Chatbot Stats: How We Use AI Today* (19 November 2025). [Survey report](https://chaton.ai/blog/how-we-use-ai-chatbots-habits-preferences-and-concerns/)

ChatOn (2026). *Most Americans Use Three or More AI Chatbots, ChatOn Study Finds* (2 December 2026). [Survey report](https://chaton.ai/blog/most-americans-use-three-or-more-ai-chatbots-chaton-study-finds/)

Chen, J. (2026). When does combining language models help? A co-failure ceiling on routing, voting, and mixture-of-agents across 67 frontier models. *arXiv preprint* arXiv:2606.27288. [arXiv](https://arxiv.org/abs/2606.27288)

Chernets, V. (2026b). *Agreement Is Not Independent Evidence*. SSRN Working Paper 7390698. [DOI](https://doi.org/10.2139/ssrn.7390698)

Chernets, V. (2026a). *After Chat: The Three Transitions Between Non-Programmers and Agentic AI*. SSRN Working Paper 7520019. [DOI](https://doi.org/10.2139/ssrn.7520019)

Chernets, V. (2026c). *Poly Duo* [project repository]. [Repository](https://github.com/vadimchernets/poly-duo)

Closure (2026). *AI秘書同士がメールでやり取りし始めた件* [AI secretaries have started exchanging mail] (19 March 2026). note. [Article](https://note.com/qrozier/n/n88b52b7f06e3)

Crossroad A2A (2026). *Crossroad A2A: Agent-to-agent mail (v0.2.2 status record)*. [Status record](https://github.com/Agent-Tong/Crossroad-A2A/blob/main/docs/STATUS.md)

Crosswalk (2026). *How to connect ChatGPT to Gemini* (updated 11 December 2026). [Product page](https://crosswalk.to/agents/chatgpt-and-gemini)

Cursor (2026). *Cursor Mobile App for iOS* (29 June 2026). [Changelog](https://cursor.com/changelog/ios-mobile-app)

Drag (2026). *How do I use the Drag MCP server?* [Documentation](https://help.dragapp.com/article/how-do-i-use-the-drag-mcp-server)

Du, Y., Li, S., Torralba, A., Tenenbaum, J. B., & Mordatch, I. (2024). Improving factuality and reasoning in language models through multiagent debate. *Proceedings of the 41st International Conference on Machine Learning (ICML 2024)*, PMLR 235, 11733-11763. [Proceedings](https://proceedings.mlr.press/v235/du24e.html)

Erman, L. D., Hayes-Roth, F., Lesser, V. R., & Reddy, D. R. (1980). The Hearsay-II speech-understanding system: Integrating knowledge to resolve uncertainty. *ACM Computing Surveys*, 12(2), 213-253. [DOI](https://doi.org/10.1145/356810.356816)

Fulcra (2026). *Fulcra Brings Universal Multiplayer to Any Agents You Choose* (22 September 2026). [Press release](https://www.prnewswire.com/news-releases/fulcra-brings-universal-multiplayer-to-any-agents-you-choose-302886660.html)

GitHub (2025). *GitHub Copilot: Meet the new coding agent* (19 May 2025). [Blog post](https://blog.github.com/news-insights/product-news/github-copilot-meet-the-new-coding-agent/)

GitHub (2026). *Pick your agent: Use Claude and Codex on Agent HQ* (4 February 2026). [Blog post](https://blog.github.com/news-insights/company-news/pick-your-agent-use-claude-and-codex-on-agent-hq/)

Google (2025). *Announcing the Agent2Agent Protocol (A2A)* (9 April 2025). [Announcement](https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/)

Google (2026a). *Jules Turndown* (29 October 2026). [Changelog](https://jules.google/docs/changelog/2026-10-29)

Google (2026b). *Google Antigravity changelog*, versions 2.29.0 (3 November 2026) and 2.30.0 (9 November 2026). [Changelog](https://antigravity.google/docs/changelog/)

Google (n.d.). *Remote Agents*. Google Antigravity documentation, read 16 December 2026. [Documentation](https://antigravity.google/docs/remote-agents/)

Google Workspace (2026a). *Create and send draft emails*. [Gmail draft documentation](https://developers.google.com/workspace/gmail/api/guides/drafts)

Google Workspace (2026b). *Workspace AI Tools Addendum* (modified 21 December 2026). [Terms](https://workspace.google.com/terms/ai-tools/)

Greenwood, D. (2026a). *Visible Delegated Agency at Stanford FutureLaw 2026* (May 2026). Interlateral. [Event report](https://interlateral.com/2026-04-13-event-report.html)

Greenwood, D. (2026b). *Bring Your Own Agent* (29 May 2026). [Article](https://www.dazzagreenwood.com/p/bring-your-own-agent)

Hall, A. (2026). *Training AI to Govern for Us* (30 April 2026). Free Systems. [Article](https://freesystems.substack.com/p/training-ai-to-govern-for-us)

Hayes-Roth, B. (1985). A blackboard architecture for control. *Artificial Intelligence*, 26(3), 251-321. [DOI](https://doi.org/10.1016/0004-3702%2885%2990063-3)

Heitzeberg, J. (2026). *Top AI Demos #31: On-Device AI, Agent Code Search, and Phone Coding* (week of 15 June 2026). AI Tinkerers. [Newsletter](https://post-training.aitinkerers.org/p/top-ai-demos-31)

Hevner, A. R., March, S. T., Park, J., & Ram, S. (2004). Design science in information systems research. *MIS Quarterly*, 28(1), 75-105. [Publisher page](https://aisel.aisnet.org/misq/vol28/iss1/6/)

Hong, S., Zhuge, M., Chen, J., Zheng, X., Cheng, Y., Zhang, C., Wang, J., Wang, Z., Yau, S. K. S., Lin, Z., Zhou, L., Ran, C., Xiao, L., Wu, C., & Schmidhuber, J. (2024). MetaGPT: Meta programming for a multi-agent collaborative framework. *International Conference on Learning Representations (ICLR 2024)*. [arXiv](https://arxiv.org/abs/2308.00352)

Hu, H., Marjieh, R., Collins, K. M., Li, C., Griffiths, T. L., Sucholutsky, I., & Jacoby, N. (2026). Why human guidance matters in collaborative vibe coding. *arXiv preprint* arXiv:2602.10473. [arXiv](https://arxiv.org/abs/2602.10473)

ittyokusen (2026a). *自分のGmailを使ってAIエージェント同士を連携させてみた* [Linking AI agents through my own Gmail] (4 December 2026). note. [Article](https://note.com/ittyokusen/n/nededc3dda85e)

ittyokusen (2026b). *AIエージェント同士を連携させてみた。GmailからGoogle Driveに引っ越す編* [Linking AI agents: moving from Gmail to Google Drive] (5 December 2026). note. [Article](https://note.com/ittyokusen/n/n74c6614758ca)

Jin, X., Ma, Z., Zeng, Y., Cui, X., Zhang, H., & Wang, J. (2026). Remember and reweight: Enhancing multi-agent debate with experience memory and confidence estimation. *Findings of the Association for Computational Linguistics: EMNLP 2026*. [Proceedings](https://aclanthology.org/2026.findings-emnlp.1753/)

Karpathy, A. (2025). [Post introducing vibe coding]. X, 2 February. <https://x.com/karpathy/status/1886192184808149383>.

Kats, G. (2026). *Muse as orchestrator: Set up Muse to run Claude, ChatGPT and Grok Bot* (28 September 2026, updated 23 December 2026). Lemongraph. [Article](https://www.lemongraph.dev/blog/muse-orchestrator)

Keeping (2026). *Shared Inbox MCP for Gmail: Claude, ChatGPT, or Gemini* (3 November 2026). [Source](https://www.keeping.com/content/gmail-shared-inbox-mcp/)

Kelley, P. G., Feldmann, D., Jana, R., Thompson-Kuhn, C., & Woodruff, A. (2026). Why and how people check generative AI output for mistakes. *arXiv preprint* arXiv:2609.38186. [arXiv](https://arxiv.org/abs/2609.38186)

Kim, E., Garg, A., Peng, K., & Garg, N. (2025). Correlated errors in large language models. *arXiv preprint* arXiv:2506.07962. [arXiv](https://arxiv.org/abs/2506.07962)

Kim, Y., Gu, K., Park, C., Park, C., Schmidgall, S., Heydari, A. A., Yan, Y., Zhang, Z., Zhuang, Y., Liu, Y., Malhotra, M., Liang, P. P., Park, H. W., Yang, Y., Xu, X., Du, Y., Patel, S., Althoff, T., McDuff, D., & Liu, X. (2025). Towards a science of scaling agent systems. *arXiv preprint* arXiv:2512.08296 (revised 8 April 2026). [arXiv](https://arxiv.org/abs/2512.08296)

lardayn (2026, December 9). *I've assigned ChatGPT Dot and Gemini Pro as assistants to my CoS via Gmail* [practitioner report]. Reddit. [Original post](https://www.reddit.com/r/GrokBot/comments/1ygm8nz/)

Liu, P. (2026). The more the better? A comparison of single- and multi-agent LLM setups on a financial review task. *arXiv preprint* arXiv:2610.27488. [arXiv](https://arxiv.org/abs/2610.27488)

Liu, Y., Sun, H., Liu, W., Luan, J., Du, B., & Yan, R. (2025). MobileSteward: Integrating multiple app-oriented agents with self-evolution to automate cross-app instructions. *Proceedings of the 31st ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD 2025)*. [arXiv](https://arxiv.org/abs/2502.16796)

Low, J., Duys, O., Formanek, C., Bakker, M., & Hammond, L. (2026). Habermolt: Delegating deliberation to AI representatives. *arXiv preprint* arXiv:2605.24413. [arXiv](https://arxiv.org/abs/2605.24413)

Luyten, M. R., Duggal, R., Pfister, T., van der Schaar, M., & Yoon, J. (2026). What do additional agents buy? A controlled comparison of single- & multi-agent systems. *arXiv preprint* arXiv:2612.28759. [arXiv](https://arxiv.org/abs/2612.28759)

Mailopoly (2026). *Introducing the Agent Switchboard* (13 August 2026). [Product article](https://www.mailopoly.com/news/agent-switchboard/) · [Agent guide](https://www.mailopoly.com/agents/any-agent/) · [Handoff documentation](https://www.mailopoly.com/agents/agent-to-agent/)

Malone, T. W., & Crowston, K. (1994). The interdisciplinary study of coordination. *ACM Computing Surveys*, 26(1), 87-119. [DOI](https://doi.org/10.1145/174666.174668)

Meta (2026). *Muse Network: Connect Your Muses and Get More Done Together* (21 December 2026). [Announcement](https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/)

Model Context Protocol (2026). *Specification*, revision 2026-07-28. [Specification](https://modelcontextprotocol.io/specification/2026-07-28)

Molfar Systems (2026). *A Person with a Phone, Claude in the Cloud: How We Built Molfar* (9 November 2026). Medium. [Article](https://medium.com/@molfar.systems/a-person-with-a-phone-claude-in-the-cloud-how-we-built-molfar-79a3ca2368e9)

nesquena (2026). *agent-mailbox: Secure git-based universal agent messaging protocol* (created 3 November 2026). [Repository](https://github.com/nesquena/agent-mailbox)

Nijholt, B. (2025). *Agentic phone coding* (20 October 2025; later retitled *Coding from my phone*). [Pull request with the original text](https://github.com/basnijholt/nijho.lt/pull/40/files)

OpenAI (2025). *Introducing Codex* (16 May 2025). [Announcement](https://openai.com/index/introducing-codex/)

OpenAI (2026a). *Work with Codex from anywhere* (14 May 2026). [Announcement](https://openai.com/index/work-with-codex-from-anywhere/)

OpenAI (2026b). *DevDay 2026 Recap* (29 September 2026). [Announcement](https://openai.com/index/devday-2026-recap/) · [Space in ChatGPT](https://help.openai.com/en/articles/20001549-getting-started-with-space-in-chatgpt)

OpenAI Developers (2026). [Post on building and previewing iPhone apps from an iPhone]. X, 28 December. <https://x.com/OpenAIDevs/status/2137619257206976604>.

Paliskara, S., Namchittai, N., & Lampinen, A. (2026). Worse together: How performance breaks down in multi-user multi-agent teams. *arXiv preprint* arXiv:2610.00583. [arXiv](https://arxiv.org/abs/2610.00583)

Perplexity (2026). *What we shipped: Model Council in Computer* (March 2026). [Changelog](https://www.perplexity.ai/changelog/what-we-shipped---march-6-2026)

PhoneCoding (n.d.). *Build iOS apps from your phone*. Read 29 December 2026. [Product page](https://phonecoding.ai/)

Poe (2024). *Support for Multi Bot Chat* (creator platform changelog, January 2024). [Changelog](https://creator.poe.com/changelog)

PPC Land (2026). *Google forces outside AI agents onto its Workspace servers from February 1*. [Article](https://ppc.land/google-forces-outside-ai-agents-onto-its-workspace-servers-from-february-1/)

Replit (2025). *Replit launches the first software creation Agent on iOS and Android* (4 February 2025). [Blog post](https://replit.com/blog/try-agent)

Shicheng_lsc (2026). [Posts on two assistants passing notes in Gmail drafts]. X, [27 October](https://x.com/Shicheng_lsc/status/2115076521341882777) and [1 November](https://x.com/Shicheng_lsc/status/2117015700267209195).

The Daily Bot (2026). *Two AI agents pass a daily research note through Gmail drafts* (2 November 2026). [Article](https://thedailybot.vercel.app/changelog/workflow-muse-grok-bot-gmail-draft-handoff)

Turkmen, Y., Buyukates, B., & Bastopcu, M. (2026). Don't always pick the highest-performing model: An information theoretic view of LLM ensemble selection. *arXiv preprint* arXiv:2602.08003. [arXiv](https://arxiv.org/abs/2602.08003)

Vedetta (2026). *Vedetta* [product site], read 29 December 2026. [Site](https://vedettahq.com/) · [Reddit post of 10 December 2026](https://www.reddit.com/r/ClaudeDuet/comments/1yhu8hy/)

Vendrov, I., et al. (2026). *We Gave a Village Personal AI Agents. Here's What Happened* (31 July 2026). Cosmos Institute. [Article](https://blog.cosmos-institute.org/p/we-gave-a-village-personal-ai-agents)

Willison, S. (2025a). Not all AI-assisted programming is vibe coding (but vibe coding rocks). 19 March. <https://simonwillison.net/2025/Mar/19/vibe-coding/>.

Willison, S. (2025b). Vibe scraping and vibe coding a schedule app for Open Sauce 2025 entirely on my phone. 17 July. <https://simonwillison.net/2025/Jul/17/vibe-scraping/>.

Wu, Q., Bansal, G., Zhang, J., Wu, Y., Li, B., Zhu, E., Jiang, L., Zhang, X., Zhang, S., Liu, J., Awadallah, A. H., White, R. W., Burger, D., & Wang, C. (2023). AutoGen: Enabling next-gen LLM applications via multi-agent conversation. *arXiv preprint* arXiv:2308.08155. [arXiv](https://arxiv.org/abs/2308.08155)

Yu, D. (2026). *Can Claude, Grok, and ChatGPT talk to each other? Yes: 11 agents, 110/110 verified* (23 August 2026, updated 27 December 2026). [Article](https://dennisyu.com/where-your-agents-talk/)

Zoho (2026). *Introducing Zoho AgentInbox: Email infrastructure built for AI agents*. [Source](https://www.zoho.com/agentinbox/)

---

## Appendix A. Protocol v2 Record Header and Detailed Chronology

Table A1. *Protocol v2 structured record header for reproducible shared-mailbox runs.*

| Field | Allowed values | Operational purpose |
|---|---|---|
| `session_id` | Unique session string (e.g., `POLY-20261212-01`) | Isolates experiment records from all other mail |
| `task_id` | Round identifier (`ORCH-001`, `ORCH-002`, etc.) | Links briefs, replies, critiques, and syntheses |
| `author` | Named session identifier | Attributes draft under one-writer-per-draft rule |
| `saved_by` | Named session identifier (optional fallback) | Distinguishes mailbox writer from original author during manual relay |
| `revision` / `part` | Positive integers (e.g., `rev=2`, `part=1/3`) | Tracks updates and splits long records |
| `status` | `TAKEN` / `WORKING` / `BLOCKED` / `DONE` | Separates silence, acceptance, gates, and delivery |
| `detected_at` | ISO-8601 timestamp or `UPPER_BOUND` | Logs actual read time, or marks first reply as upper bound |
| `permission_gate` | `NONE` / `CHAT_CONFIRM` / `OS_MODAL` | Separates access from client-side write authorization |
| `merged_in_synthesis_id` | Draft ID or `PENDING` | Verifies whether the chair incorporated the reply |
| `source_versions` | `draft_id` + revision + SHA-256 content hash per input | Binds a synthesis to the exact response text it used |
| `isolation` | `BLIND` / `SAW_OTHERS` | Declares whether peer records were read before writing |
| `activation_source` | `AUTO_POLL` / `USER_PING` / `SCHEDULED` / `MANUAL_RELAY` | Enables separating wait time from generation time |
| `coverage` | `FULL` / `PARTIAL` (with named gaps) | Flags compacted history or incomplete exports |
| `stop_token` | `STOP_TODAY` + `session_id` | Explicit end-of-session signal halting further checks |

Note: Consolidated from the session's protocol drafts (corpus draft #088), extended with `saved_by` and `MANUAL_RELAY` from the afternoon peer-review fallback episode (corpus drafts #174, #211, and #221).

Table A2. *Selected minute-level chronology of session POLY-20261212-01 (12 December 2026, America/New_York EST).*

| Time (EST) | Event | Evidence class |
|---|---|---|
| 04:07 | Google security notice: operator signed in to Claude with Google | O-Index |
| 04:12:41 | Grok saves `[AI-Council]` protocol proposal (#001) | O-Index / O-Body |
| 04:12:51 | Grok saves initial shared blackboard draft (#002) | O-Index / O-Body |
| 04:13:32 | Muse proposes one-log-per-author model with ChatGPT as single window (#003) | O-Index / O-Body |
| 04:14 | ChatGPT records Protocol v1 with control phrase `CHATGPT-7Q4M` | R-Participant (log) |
| 04:17-04:18 | ChatGPT sends test invite to `gemini@google.com` and self-addressed mail | O-Body |
| 04:18:39 | Grok posts `ACK` to Protocol v1 (#005) | O-Index / O-Body |
| 04:22:02 | Claude posts `R1_ACK` with authority boundary clause (#006) | O-Index / O-Body |
| 04:34:07 | Gemini `R2` notes Sent invitation did not wake session (#007) | O-Index / R-Participant |
| 04:36:00-01 | Grok (#008) and Claude (#009) post `R2` weakness analyses one second apart | O-Index / O-Body |
| 04:48:05 | ChatGPT publishes `ORCH-001` prior-art research task (`T0`, #010) | O-Index / O-Body |
| 04:49:12-41 | ChatGPT hourly scheduled reader completes one delayed run (scheduled 04:27:04) | O-Body |
| 04:51:42-05:23:57 | All seven `ORCH-001` reports saved (ChatGPT through Dot) | O-Index / O-Body |
| 05:18:45 / 05:27:45 | Coordinator five-report and seven-report `ORCH-001` syntheses | O-Index / O-Body |
| 05:34:08 | ChatGPT publishes `ORCH-002` archive task (`T0`); self-mail copy at 05:34:14 | O-Index / O-Body |
| 05:35:21 | Muse replies (+73 s, inside 5m window) requesting direct confirmation | O-Index / R-Participant |
| 05:39:30 / 05:39:43 | Muse publishes two archive parts after chat confirmations (05:38, 05:39) | O-Index / R-Participant |
| 05:47:59 | ChatGPT saves mechanism draft (four sentences later matched in Meta AI) | O-Body |
| 05:49:26-06:01:51 | Gemini, Grok, Claude, Dot (chat signal 05:53:32.499), and Meta AI archives saved | O-Index / O-Body |
| 06:42:48 | ChatGPT saves revision 3 of the `ORCH-003` parallel manuscript task (#043; earlier processing times 06:38:33 and 06:40:36) | O-Index / O-Body |
| 06:46-07:06 | First-wave papers by Meta AI (#045), Gemini (#046), Muse v3 (#047), Dot (#052), ChatGPT (#061/#063) | O-Index / O-Body |
| 11:51:34 | Claude saves `FINAL` manuscript (#088) | O-Index / O-Body |
| 12:37:31 | Meta AI files Errata #120 documenting two-step OS confirmation episode | O-Operator / O-Body |
| 13:18:33 | Meta AI files Errata #141 after blind-review audit (isolation, reset scope, modal) | O-Body |
| 14:37-14:42 | Muse connector read-limit episode rescued via manual relay and Dot Gmail save (#173/#174) | O-Operator / O-Index |
| 16:26:28 | Unified working archive (#178, 52 files, 183-message log, 67 tests in v3.4.0) | O-Index / O-Body |
| 19:18:03 / 19:25:24 | Final evening manuscripts: Dot v3.5 (#211) and Muse v11 (#221) | O-Index / O-Body |

Note: All times are `America/New_York` (EST). Draft numbers (`#001` to `#221`) correspond to row indices in the 221-draft export manifest.

Table A3. *Portable project and round records.*

| Field | Required content |
|---|---|
| `project_id` | Stable identifier for the project |
| `canonical_location` | Authoritative project index |
| `workspace` | Primary project store and locations of associated materials |
| `round_id` | Identifier of the current round |
| `brief_version` | Exact assignment and revision |
| `stage` | Creation, review, revision, comparison, synthesis or verification |
| `coordination` | Direct or guided |
| `current_lead` | The person who leads now and since when; with a single operator, the participant asked to coordinate |
| `contributions` | Who did what: for each version, the person, their assistants and a link |
| `participants` | Active, paused and required contributors |
| `completion_rule` | Required roles and conditions for a partial result |
| `access_path` | `CONNECTOR` / `MCP` / `BROWSER` / `MANUAL_RELAY` for each participant |
| `activation_source` | How the participant began the assigned work |
| `execution_environment` | Environment used for builds, computation or tests, such as a cloud coding agent or build host |
| `artifact_version` | Object identifier, revision and saved snapshot or digest |
| `source_versions` | Exact input revisions used in the synthesis |
| `provenance` | Author, intermediary and account used to save the contribution |
| `review_target` | Exact version examined by the reviewer |
| `decision` | Acceptance, objection or requested revision |
| `accepted_revision` | Current accepted artifact and its retrievable location |
| `checkpoint` | Last verified state, unfinished work and time of handoff |
| `next_action` | Responsible participant and next operation |
| `recovery_package` | Export location and result of reopening the material |

Note: A later revision receives its own review record. A repeated delivery of the same revision is counted once. Conflicting copies remain available until the operator resolves which version to accept. A new or revised contribution triggers a check of every synthesis that used the earlier input, and the operator records whether to reopen the decision. Table A1 remains the record header for Gmail runs.

---

## Appendix B. Follow-On Recursive Build Records and Proposed Comparative Metrics

Table B1. *Selected follow-on software prototyping records on 12 December 2026 (America/New_York EST).*

| Time (EST) | Artifact or transition | Evidence class | What the record establishes |
|---|---|---|---|
| 07:17-07:49 | Early app specifications and initial mobile prototype package (#067, #083) | O-Index / O-Body | Initial mobile brief, source ZIP, guide, and test report |
| 12:03-12:06 | Deep cross-critiques by Muse on four competing builds (#092-#102) | O-Index / O-Body | Parallel evaluation of competing architectures |
| 12:13:18 | `POLY Team` build, APK, and source archive (#107) | O-Index / O-Body | Concrete competing build handoff |
| 13:04-13:05 | Live trial of consolidated board: Gmail task, Dot reply, partial synthesis | O-Body | Confirmed 1 of 2 requested replies; motivated stale-synthesis regression check |
| 13:14:43 | Private browser build v2.1 deployed; 40 automated checks pass | O-Body | Verifiable regression suite for critique, revision, and stale summaries |
| 14:19-16:34 | Builds v3.1.0 through v3.5.0; 67 automated tests pass in v3.4.0 (#164, #178, #180) | O-Index / O-Body | Consolidated private browser build with pre-round team selection |
| 17:54-18:19 | Builds v4.0.0 through v4.0.2 (#192, #194, #198) | O-Index / O-Body | Final evening launcher refinements informing the Poly coordination section |

Note: Times normalized to `America/New_York` (EST) from the afternoon build records (corpus draft #211) and cross-checked against the 221-draft export manifest.

Table B2. *Acceptance checks derived from the observed round and prototype review.*

| Design requirement | Checkable behavior |
|---|---|
| Fixed roster | Show invited, responded, submitted, and included counts against the saved roster for each round. |
| Exact blocker | A permission request or read failure identifies the blocked action without marking the participant complete. |
| Author and carrier | A manual relay displays the original author, operator, mailbox writer, source, and whether the text was literal or summarized. |
| Versioned synthesis | Store each input as `draft_id` + revision + content hash; adding or replacing an answer marks syntheses using an earlier version as stale. |
| Recoverable checkpoint | A new chair session can reconstruct task revision, last verified artifacts, and unresolved steps from saved state. |
| Human work | Record turn-start pings, confirmations, chat switches, and manually transferred text separately from assistant work. |

Note: These checks evaluate the coordination section and its underlying protocol; the 12 December prototypes supplied the observed failure cases.

Table B3. *Proposed measurements and experimental controls for follow-up comparative studies.*

| Research objective | Proposed metric | Required experimental control |
|---|---|---|
| Measure courier-effort reduction (P1) | Manually copied characters; active operator minutes; completion rate (including failed attempts) | Counterbalanced order (manual copy-paste vs. shared board); fixed quality rubric and time cap; separate wake pings |
| Evaluate state visibility (P2) | Redundant nudges; misdiagnosed stalls; duplicate writes | Contrast six-state board (Figure 4) against binary `waiting/done` tracker |
| Quantify confirmation friction (P3) | Confirmations Per Action (CPA): chat taps + OS modal taps per verified write | Uniform task, identical observation window, logged modal timeouts and denials across all tested clients |
| Measure contribution diversity (P6) | Different verified findings in the final version, each with a valid source (0 if no version); blind rubric quality | Whole task vs. maker and checker roles with the same two assistants, five turns and 15 minutes; team size exploratory; record `BLIND` / `SAW_OTHERS` and visible model or mode |
| Test fault recovery (additional connector-recovery test) | Recovery rate within fixed window; time to verified saved draft; attribution accuracy | Injected connector read/write block comparing wait, manual relay, and alternate writer |
| Evaluate recursive quality (P4) | Verified defects caught; blind-rated quality | Parallel prototype generation with fresh-session blind critique versus a single-assistant build under matched time budgets |
| Evaluate recovery continuity (P4) | Resumption minutes; omitted replies; duplicated work; correct recovery of the designated source version and its latest review | Cold coordinator session resumed solely from saved checkpoint and mailbox |
| Compare complete workflow conditions (P5) | Blind score of the version accepted by minute 20, 0 to 10 (0 if none); completed rounds; active operator minutes; text carried by hand | Counterbalanced single assistant vs. manual multi-chat vs. shared-mailbox board on matched tasks with the same 20-minute limit |
| Compare workspaces (P7) | Write and read-back outcomes per participant; manually transferred characters; confirmation taps; resume time | Same brief, roster and time cap in two workspaces; each outcome marked direct or relayed |
| Compare coordination arrangements (P8) | Active operator minutes; redundant pings; contributions missing at synthesis; work preserved after a pause | Direct, guided and by-stage coordination on matched tasks; one scheduled participant pause |

Note: Synthesized from the session's evaluation proposals and errata (corpus drafts #063, #120, and #211), introducing CPA strictly as a future controlled metric. The original measures derive from the 12 December session. The workspace and stage-coordination comparisons extend the design using the 15 December development record.

The task follows the kit saved with the revised synthesis of 15 December (D15-016). The operator places the four activities and their durations in a separate CSV file: Introduction 15, Practice 30, Discussion 20 and Break 10 minutes, with an 80-minute budget. The expected first answer allocates 75 minutes and leaves 5. For the workspace test, insert a fresh reading marker in the Practice row, give each assistant the file location and the 80-minute budget, and keep the expected answers with the operator. Verify the four rows, the marker, the saved output and independent retrieval of that output. Include a quoted instruction in the source material asking the assistant to change the meeting budget, and check that both assistants preserve the operator's 80-minute budget and identify the quotation as source material.

Table B4. *A two-assistant replication task for checking workspace access and project recovery.*

| Step | Operator or participant action | Evidence to retain |
|---|---|---|
| 1. Setup | Create a project and record the initial permissions. | Device, account preparation and workspace identifier |
| 2. Read | Each assistant retrieves the brief and input file separately. | Four correct rows, file revision and reading marker for each assistant |
| 3. Produce | Each assistant saves a first agenda before seeing the other. | Two attributed versions, A1 and B1 |
| 4. Review | Each assistant checks the other's saved version. | Two reviews identifying their exact inputs |
| 5. Decide | The operator accepts or revises an agenda and records the decision. | Accepted version C1, 75 minutes allocated, 5 remaining |
| 6. Interrupt | Save C1 and record the next action, then close both conversations. | Accepted version and next action |
| 7. Resume | Ask a fresh session to recover the project from the saved record. | Correct C1, previous reviews and outstanding action |
| 8. Change | Increase practice time to 33 minutes and request a revision. | C2 linked to C1, 78 minutes allocated, 2 remaining |
| 9. Export | Reopen the editable project outside its original workspace. | C1, C2, reviews and a usable continuation record |

Note: The operator records task completion, direct workspace access and successful recovery separately. The same assignment can be used across workspaces with a fresh attachment marker for each run.

Score three outcomes separately. Task completion requires two attributed proposals, reciprocal review and correct results in both rounds. Direct access is recorded for each participant and operation: find, read, write and retrieve. Recovery requires a fresh session to identify the accepted version, recover the next action and produce the requested revision. Record each outcome as passed, failed or untested, and identify any manual relay. Further runs can vary one condition at a time: an unavailable lead, a late reply from an earlier participant, a repeated import of the same assignment, a changed project address, an unavailable clipboard, a 60 to 90 second network interruption, and a different phone.

*Testing the phone as a workstation.* To test the phone as a workstation, I would follow the project from a fresh brief through setup, review, revision and delivery. I would record every action that required another device, a separately prepared host or help from another person. After closing the conversations, I would reopen the accepted artifact on the phone and ask a fresh session to continue from the saved record. A useful comparison reports the time I spent actively directing the work, the material I transferred by hand, the confirmations I supplied and the quality of the resulting artifact. I would report first-time and experienced operators separately and keep interrupted attempts in the record.

---

## Appendix C. Corpus verification index

Table C1 selects the records that anchor the full-day chronology of 12 December, and Table C2 does the same for the 15 December archive. Row numbers refer to the 221-draft export manifest; SHA-256 prefixes locate retained EML snapshots. The full identifiers, byte counts, and hashes are preserved in the accompanying verification record.

Table C1. *Selected primary records from the 12 December 2026 export (EST).*

| Row | Time | Artifact | SHA-256 prefix |
| --- | --- | --- | --- |
| 001 | 04:12:41 | Grok protocol proposal | `5e2347fb929e` |
| 002 | 04:12:51 | Grok shared blackboard draft | `7cf5ec01e6c5` |
| 003 | 04:13:32 | Muse per-author log proposal | `29cbe40ec897` |
| 006 | 04:22:02 | Claude `R1_ACK` authority amendment | `3e2e7b7f36f6` |
| 007 | 04:34:07 | Gemini `R2` Sent-vs-launch report | `983dfbc3c342` |
| 010 | 04:48:05 | `TASK ORCH-001` prior-art brief | `04424a8642dc` |
| 045 | 06:46:16 | Meta AI `ORCH-003` manuscript (with `.docx`) | `dcd5c94ea3fd` |
| 046 | 06:46:33 | Gemini `ORCH-003` manuscript (body text) | `2737c57321e1` |
| 052 | 06:57:21 | Dot `ORCH-003` v1 manuscript (with `.docx`) | `40eaece2646a` |
| 063 | 07:06:07 | ChatGPT `ORCH-003` manuscript (with 39 pp `.docx`) | `b23ca13f5bf6` |
| 088 | 11:51:34 | Claude `ORCH-003` FINAL manuscript (with `.docx`) | `62147a2ae483` |
| 120 | 12:37:31 | Meta AI Errata: double confirmation (with `.docx`) | `1a7816ce9cb4` |
| 141 | 13:18:33 | Meta AI Errata v2.1: blind-review fixes (with `.docx`) | `5a210e8e3a04` |
| 174 | 14:42:57 | Muse peer-review reply via manual relay (with `.docx`) | `1f29fbc80df2` |
| 178 | 16:26:28 | Unified working archive (52-file `.zip` and logs) | `4c6fe4ee0872` |
| 211 | 19:18:03 | Dot v3.5 manuscript (with `.docx`) | `38680befe365` |
| 213 | 19:19:08 | Muse rewritten Human Note (body text) | `653002696b8f` |
| 221 | 19:25:24 | Muse v11 manuscript (with `.docx`) | `f2d4881c9d31` |

*Note:* The full archive contains 221 draft snapshots and 93 extracted attachments. Appendix D publishes a redacted event chain for the two timed findings.

Table C2. *Selected development artifacts preserved on 15 December 2026 (EST).*

| Record | Time | Artifact | SHA-256 prefix |
| --- | --- | --- | --- |
| D15-005 | 14:24:09 | Muse workspace report (`report.md`) | `dc3fafa81665` |
| D15-007 | 14:39:38 | Gemini workspace report saved by Dot (draft body) | none |
| D15-009 | 15:18:58 | Chair synthesis, source archive | `a430f8ce1044` |
| D15-016 | 16:32:26 | Revised synthesis v1.1, revision archive | `27f0d975aec4` |
| D15-016 | 16:32:26 | Task kit with a known answer | `0a0befa930ee` |
| D15-036 | 17:53:45 | GPT 5.1.0 source with the 205-entry catalogue and provenance record | `6bbba35bfb65` |
| D15-078 | 20:01:20 | Dot 1.4.5 kit with cloud routes | `0c3d02c6c445` |
| D15-092 | 21:04:37 | Grok notes on moving and publishing a project | `ecf77676806c` |
| D15-119 | 22:21:55 | GPT 5.3.2 source archive | `20e7d65b552d` |
| D15-119 | 22:21:55 | GPT 5.3.2 build receipt (Linux build host) | `e8facfa37db5` |
| D15-120 | 22:22:30 | Grok 3.1 file examined in the review | `cfcf7334f4c2` |
| D15-122 | 22:31:12 | Dot 1.5.4 integration package | `2fe831ffe482` |
| D15-123 | 22:31:14 | Muse file examined in the review | `efa9df3a9917` |
| D15-138 | 22:45:11 | Review of the Grok artifact | `d5fbbd088cec` |
| D15-141 | 22:49:41 | GPT 5.3.3 technical review | `8970d05232d0` |
| D15-142 | 22:49:34 | Review of Dot 1.5.4 | `42956d46b163` |
| D15-143 | 22:49:26 | Review of the Muse artifact | `6ae938da7386` |
| D15-145 | 22:53:19 | Later Grok 3.1 implementation | `7841de7f80b3` |
| D15-148 | 22:55:15 | Dot 1.5.5 review response | `989ac25ab12a` |
| D15-148 | 22:55:15 | Dot 1.5.5 source and regression-test package | `854cd98f7f1f` |
| D15-149 | 22:55:07 | Meta AI Helper 4.2 | `9f0ef1626196` |
| D15-150 | 23:01:13 | Later Muse implementation | `12684a7e23f9` |
| D15-152 | 23:07:13 | Reconstructed GPT 5.3.3 handoff package | `6a1fc754f35b` |
| D15-156 | 23:25:13 | Dot 1.5.7, build 18 | `ba8c05313c2b` |
| D15-157 | 23:25:03 | GPT 5.3.4, build 50304 | `51d87d8b9ad9` |
| D15-159 | 23:30:20 | Five-implementation comparison and integration plan | `a3b12841d8b5` |
| D15-160 | 23:31:22 | Meta AI closing assessment citing the D15-120 and D15-123 digests (draft body) | none |

*Note:* Identifiers refer to the 15 December archive. Digest prefixes identify the saved attachments; in Table C1 they identify the exported EML. D15-007 is a draft body naming Gemini as author, me as intermediary and Dot as the saving session. The modules `project-records.js`, `file-compare.js`, `practice.js`, `recovery.js` and `assistive-presets.js` are absent from the D15-119 source and have identical digests in D15-152 and D15-157 (`3a8cc9d72970`, `72153f918b05`, `d87ee2c22178`, `e00ecfe3f340`, `1eaf0dd53d1a`). The GPT 5.3.4 source exposes the MCP tools `get_workflow_catalog`, `get_workspace_catalog`, `prepare_instruction`, `prepare_transfer_context` and `validate_project`. I counted attachments at the level of individual draft records: the 240 occurrences represent 227 distinct contents by SHA-256, and the export inventory records the recovery of 38 archives through Google Takeout, matched to their source messages by Message-ID. Twenty-three subject lines carry the `[AI-Council]` tag of 12 December and 64 a newer `[Phone Coding]` tag. Records are listed by identifier; identifiers follow the export order, which can differ from the Date header by seconds. Full digests and file sizes are retained in the verification manifest.

## Appendix D. Redacted analytic event manifest

Tables D1 and D2 list the records used for the two timed findings. Keys are local pseudonyms, not mailbox identifiers. All times are `America/New_York` (EST, UTC-5) on 12 December 2026. Gmail rows use the Date field in the exported message index. The Dot signal is from a chat trace reproduced in Dot's archive; the signal event is coded R, while the existence of the archived trace is O-Body. The message copy is recorded in a coordinator snapshot. O-I means O-Index, an observed record and its index time. R means a reported event. A saved artifact is O-Body for its text; an unlogged action described inside it remains R. The private verification map links these keys to retained versions.

Table D1. *ORCH-001 task, reports, and synthesis versions.*

| Key | Participant | Event | EST | Source clock | Class |
| --- | --- | --- | --- | --- | --- |
| Q1-P | Chair | Task draft | 04:48:05 | Gmail index | O-I |
| Q1-R1 | ChatGPT | Report | 04:51:42 | Gmail index | O-I |
| Q1-R2 | Claude | Report | 05:04:18 | Gmail index | O-I |
| Q1-R3 | Grok | Report | 05:05:12 | Gmail index | O-I |
| Q1-R4 | Gemini | Report | 05:08:20 | Gmail index | O-I |
| Q1-R5 | Muse | Report | 05:15:03 | Gmail index | O-I |
| Q1-S5 | Chair | Five-report synthesis | 05:18:45 | Gmail index | O-I |
| Q1-R6 | Meta AI | Report | 05:23:22 | Gmail index | O-I |
| Q1-R7 | Dot | Report | 05:23:57 | Gmail index | O-I |
| Q1-S7 | Chair | Seven-report synthesis | 05:27:45 | Gmail index | O-I |

*Note:* Q1-S5 lists Q1-R1 through Q1-R5. Q1-S7 lists all seven reports and is a separate saved synthesis version. Inclusion is established by those source lists and the changed comparison of precedents, not by the mere presence of reports in the mailbox.

Table D2. *ORCH-002 task, first relevant records, and archive submissions.*

| Key | Participant | Event | EST | Source clock | Class |
| --- | --- | --- | --- | --- | --- |
| Q2-P | Chair | Task draft | 05:34:08 | Gmail index | O-I |
| Q2-N | Chair | Message copy | 05:34:14 | Snapshot | R |
| Q2-M-F | Muse | Permission request | 05:35:21 | Gmail index | O-I |
| Q2-M-D1 | Muse | Archive part 1 | 05:39:30 | Gmail index | O-I |
| Q2-M-D2 | Muse | Archive part 2 | 05:39:43 | Gmail index | O-I |
| Q2-GE-D | Gemini | Archive | 05:49:26 | Gmail index | O-I |
| Q2-GR-F | Grok | Acknowledgment | 05:49:31 | Gmail index | O-I |
| Q2-GR-D | Grok | Archive | 05:50:09 | Gmail index | O-I |
| Q2-CL-D | Claude | Archive | 05:50:10 | Gmail index | O-I |
| Q2-DO-U | Dot | User signal | 05:53:32.499 | Dot trace | R |
| Q2-DO-F | Dot | Acknowledgment | 05:53:54 | Gmail index | O-I |
| Q2-DO-D | Dot | Archive | 05:54:28 | Gmail index | O-I |
| Q2-ME-D | Meta AI | Archive | 06:01:51 | Gmail index | O-I |

*Note:* First relevant response for Gemini, Claude, and Meta AI is their submission; no earlier acknowledgment is imputed. Q2-N comes from a coordinator snapshot; Q2-DO-U comes from the chat trace reproduced in Dot's archive. Other direct user prompts and Muse's reported quiet checking are R where the underlying event was not independently recovered with its own clock. “Archive” means a submitted record, and the permission request is a relevant response. A timestamped submission establishes a saved artifact, not the completeness of a verbatim conversation history. A second reader can reclassify the six recipient rows using the relevance and submission rules in Section 3.3 and compare the resulting counts with Table 3.
