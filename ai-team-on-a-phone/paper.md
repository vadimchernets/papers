# Phone Coding: Automated AI Team Orchestration on a Smartphone via Gmail

*A field study of seven personal AI assistants, recursive software development and portable project coordination*


Vadym Chernets, PhD · PolyHelper, New York, USA · ORCID [0009-0007-4845-3163](https://orcid.org/0009-0007-4845-3163)  
Correspondence: vadimchernets9@gmail.com  
Version of record: [polyhelper.ai/research/ai-team-on-a-phone](https://polyhelper.ai/research/ai-team-on-a-phone/) · Archived copy: [GitHub](https://github.com/vadimchernets/papers/tree/main/ai-team-on-a-phone)

Keywords: Phone Coding; multi-assistant coordination; consumer assistants; unsent Gmail drafts; blackboard architecture; smartphone-led coordination; human control plane; Model Context Protocol; recursive software prototyping; confirmation friction; replication protocol; paired-session correlation; shared mailbox; artifact provenance; project recovery; portable project record; one-window orchestration; assistant activation; release from a phone

---

## Abstract

*Phone Coding* removes the need for a computer: now anyone can create any project right on a phone.

Websites and online stores, mobile apps, video games and 3D worlds, AI agents and robots, business platforms and learning systems, architectural designs of buildings and cities, designs of cars, aircraft and spacecraft.

And all of it only on your smartphone, with no laptop or computer.

Leading several AIs as one team is its advanced form, and this study documents that form: I used a smartphone to direct seven personal AI assistants through a day of research, peer review and software development. On 12 December 2026, I connected ChatGPT, Claude, Gemini, Grok, Meta AI, Muse and Dot to one personal Gmail account through their native Gmail connectors and coordinated the team without writing orchestration code. Unsent drafts carried assignments, reports, critiques and software archives across the seven conversations. The phone was my control surface, while computation and software builds ran in external environments. I worked mainly in the chair's chat and opened the other assistants when a task needed a direct prompt or approval.

The 15-hour session produced 221 indexed drafts and 93 attachments. The team established a working coordination protocol within 24 minutes and completed a seven-report investigation in 39 minutes 40 seconds. Within a five-minute activation window, one of six recipients had replied and none had submitted the requested archive; the first completed submission followed 35 seconds later. The team then developed five prototype lines for a mobile companion to the method.

Three days later I ran the method again from my phone; that archive holds 160 drafts and 240 attachments. The team first searched for places to keep a project beyond Gmail drafts and built the resulting catalogue of 205 workspaces, access routes, execution services and components into its companion apps, together with routes to cloud coding agents and hosted build services. Phone Coding sits above such services and uses them as execution environments, while the shared project record stays outside each of them. One participant continued another's interrupted software branch from a saved source archive and a technical review, which shows why a review needs to identify the exact artifact it examined. I use these records to extend the replication protocol to other shared workspaces. I have made the workflow available in Poly: AI Learning so readers can repeat it on their own phones using two assistants and a short exercise with a known answer.

On 21 December I gave one software task to six assistants on a laptop and six on a phone, then asked each side to combine its versions, and six judges scored the twenty applications blind. The phone matched the laptop in time and quality (8.67 against 8.60 out of 10 in the first stage; 9.00 against 9.24 in the second, in 186 s against 379 s), every application ran without browser errors, and the best of the twenty was the version ChatGPT combined on the phone (9.67).

On 31 December I led whole teams from one window. I gave the brief in a single conversation on my phone, and the assistant there asked the others and returned with their answers: Grok Bot led four assistants, Muse three and Dot two. After sign-in, one round put a brief to six assistants and returned four correct answers in 2 min 14 s, and a direct start from Dot put ChatGPT's answer in the shared mailbox about 24 seconds later. The same day the team studied the way out of the chat. I describe how a project starts from a phone and how each kind of product is released from it: a page, a game, an app for Android or iPhone, a store, a book, a course, a study, a video, a 3D world or design, an AI agent, a business. Every kind has a last check, made by a person who did not build it.

In the same comparison one of the three phone combinations beat the best single phone version. I propose an equal-time test of one assistant against a team, and four steps from a first team of AIs to a project handover and a group decision.

## Executive summary

I can give several personal AI assistants a common assignment from my phone, ask them to examine one another's work and return to a saved version when a conversation ends. The shared project record lets me spend my time directing and checking the work.

Through 2025 and 2026, my agentic work was centered on a laptop. I regularly used command-line agents to create folders, build applications, run test suites, and continue work overnight. Stepping outside with only a smartphone broke that workflow, because combining several assistants on a phone meant copying paragraphs back and forth by hand. On 12 December 2026, I turned the native email connectors of consumer assistant apps into a shared workspace for seven named assistant sessions and directed the day's research and software-prototyping workflow from my phone.

The arrangement rests on a simple split between two planes. A personal Gmail account acts as the data plane, where unsent drafts hold task briefs, per-author reports, peer reviews, source archives, and coordinator syntheses. On 12 December, apart from one wake-path test in Phase 1, no message left the mailbox. I act as the control plane from my smartphone, speaking mainly in one chair window (ChatGPT) while opening other assistant apps only to send a brief turn-start ping or tap a confirmation prompt. In the core rounds, assistants fetched tasks and saved results in Gmail, sparing me from copying task and result prose across chats. A later connector failure required one attributed manual relay.

The day unfolded across four phases from 04:12:41 to 19:25:24 EST and produced 221 indexed Gmail drafts and 93 attachments. Within the first 24 minutes the sessions agreed on a subject tag (`[AI-Council]`), one writer per draft, a single coordinator status summary and a rule separating mailbox text from user authority. All seven sessions then returned prior-art reports (`ORCH-001`), and the chair saved a seven-report synthesis 39 minutes 40 seconds after posting the task. In a five-minute activation window (`ORCH-002`), one of six recipients (Muse) replied after 73 seconds and asked for direct confirmation before exporting its chat history; the other five began after short direct pings and delivered archives between 15 and 28 minutes after the task was published.

In the afternoon, the same coordination method turned recursive. I tasked the group with designing a mobile interface so other people could run the same workflow without manual setup friction. Five competing prototype lines emerged alongside specifications and cross-assistant critiques, with a consolidated private browser build passing 40 automated checks in v2.1 and 67 tests in v3.4.0. A live board trial surfaced a stale-synthesis issue whenever late replies arrived. During peer review, one assistant (Muse) hit a Gmail connector read limit; I relayed the critique text manually into its chat and another participant (Dot) saved the attributed reply back to Gmail, establishing a human-mediated fallback path.

Three days later I ran the method a second time from my phone, and the 15 December archive holds 160 drafts and 240 attachments. The same seven named assistants worked through three steps. First the team searched for places to keep a project beyond Gmail drafts: seven contributors produced eight reports, and the revised catalogue held 205 workspaces, access routes, execution services and components. Then it built the findings into its companion apps. Just over 81 minutes after the revised catalogue was saved, a GPT build containing all 205 entries was in the mailbox, and the companions later gained routes to cloud coding sessions. Finally the team placed the method among mobile and cloud coding routes: Phone Coding sits above those services and uses them to run builds and tests, while the project record stays with the operator. Along the way one participant took over an interrupted software branch using an earlier source archive and a review of the changes in progress, and the next release kept five of the reconstructed modules byte for byte. The same archive contains successive files that kept their names while their contents changed. These examples led me to specify what a team needs to preserve between rounds and how a new participant can resume the project.

On 21 December I tested the phone against the laptop directly. Six command-line agents on a laptop and six assistant apps on a phone built the same small web application from one prompt; the phone apps saved their files to Gmail drafts. In the first stage the phone side averaged 8.67 out of 10 from six blind judges and the laptop side 8.60, in a mean of 117 s against 128 s. In the second stage each side combined its own versions: the laptop side averaged 9.24 and the phone side 9.00, in 379 s against 186 s, and the version ChatGPT assembled on the phone from six drafts scored 9.67, the highest of all twenty applications. All twenty ran in a headless browser without a console error (Section 8.4).

On 31 December I stopped walking between the apps. I spoke in one conversation on my phone, and the assistant in it led the rest. Grok Bot put one brief to my accounts and returned four correct answers, from ChatGPT, Gemini, Grok and Perplexity, in 2 min 14 s, then had ChatGPT check the others. Muse led Claude, ChatGPT and Gemini, and Dot led ChatGPT and Grok Bot. The answers were saved in Gmail drafts, as on 12 December. Section 8.7 describes the three teams and four ways to start an assistant, and Section 9.1 gives a message that asks your own assistant to lead a round.

The other half of that day was about release. A team can make a working file in minutes, and the file is useful when somebody else can open it. Section 8.8 follows a project along its whole road: how it comes in by voice, photograph, link or email, where the accepted version lives, and where each kind of product goes out, with what the team prepares, what I tap myself, the cost and the time. One assistant takes the job of release captain, and the work is finished when a person who did not make it opens the link and it works. The section covers eighteen kinds of products, from a page and a game to a course, a 3D world, a building design and a business, and Table 25 gives the last check for each. Section 8.9 answers the questions I asked that day, and a reader may have the same ones. Section 8.10 compares the agents with the main AIs of their own companies across the December rounds and shows how to use the two together.

I wanted someone reading this paper on a phone to be able to put it down and try the method on that same phone. I carried the lessons of the prototypes into the Phone Coding section of [Poly: AI Learning](https://polyhelper.ai/), available through the App Store and Google Play. A reader can start with two assistants and the short exercise in Section 9.

You can try Phone Coding on your own phone in a few minutes. Pick any two AI apps you already use (Meta AI (and Muse), ChatGPT (and Dot), Grok (and GrokBot), Claude, Gemini and others) and tell both: "Connect my Gmail," then "Make me a small app for my work: I ___. Save it in a Gmail draft with 'My app' and your name in the subject." (In Gemini, tap More under the answer, then Draft in Gmail, and type the subject yourself.) Ask each one to open the other's draft and say what it does better, and ask the one you prefer to combine the best of both and show you the finished app working on your phone. In Poly: AI Learning these steps are ready to follow, with as many assistants as you like.

Five conclusions follow from the record. Shared-mailbox authorship is a declared convention, not a cryptographically verified identity, so consequential actions require direct confirmation inside the executing assistant's own chat. Presence in the mailbox and silence are ambiguous, so a coordinator must track published, detected, accepted, delivered, verified, and merged states, while recording blockers separately. Shared readability breaks blind independence: Meta AI's later archive matched four sentences verbatim with a coordinator draft saved 13 min 52 s earlier, which identifies a concrete risk of shared-context dependence, so named sessions cannot be treated as independent votes. Confirmation friction varies by client: in one documented episode, Meta AI required two separate approvals for one critique draft (an in-chat "Yes" followed by an operating-system "Allow once" modal, where Deny or timeout silently canceled the write). Finally, a full day of mobile operation showed that the chair's chat already behaves like a mobile command terminal, so the right companion interface is a lightweight launcher and status board. On 31 December three assistants went further and led the others from one chat (Section 8.7).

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

This study delivers six contributions. First (C1), I provide a timestamped, single-day empirical record of session `POLY-20261212-01` (221 indexed Gmail drafts and 93 attachments from 04:12:41 to 19:25:24 EST), reconciled across three explicit corpus windows with strict evidence classes separating mailbox artifacts, operator observations, and participant self-reports. Second (C2), I formalize the two-plane architecture separating the passive Gmail data plane from the human control plane, together with the four storage locations where operational state resides and an explicit six-state task model. Third (C3), I document the observed intervals, the five-minute `ORCH-002` activation probe, an archived Dot chat trace aligned with Gmail timestamps (about 22 seconds to acknowledgement and 56 seconds to delivery), and an observed two-step confirmation episode in Meta AI. Fourth (C4), I trace the recursive follow-on case in which the seven-assistant group designed five competing prototype lines, cross-critiqued them, and produced design requirements for a mobile companion to the method. I also trace a later software handoff through the source archive, technical review and reconstructed build preserved on 15 December. Fifth (C5), I provide a replication protocol (Protocol v2), a working implementation in Poly: AI Learning and a short task with a known answer that readers can use to test the workflow on their own smartphones. The protocol carries structured isolation and activation headers, a human-mediated fallback for connector read limits and testable propositions for controlled comparative trials. I extend the protocol to other workspaces and specify separate checks for task completion, direct access and recovery. Sixth (C6), I document three teams led from one window on 31 December, in which one assistant started the others and collected their answers, compare four ways to start an assistant by time and setup (Section 8.7), and describe the route from a brief to a released product for eighteen kinds of products, with a check for each (Section 8.8).

Section 2 positions the work against blackboard systems, multi-agent frameworks, MCP/A2A protocols and 2026 mobile comparators, and Section 2.5 compares mobile and cloud coding routes by how a project starts, runs and resumes. Section 3 details the seven participants, three corpus windows, evidentiary coding rules and the separate 15 December archive (Section 3.4). Section 4 lays out the two-plane architecture, four state locations, and confirmation mechanics. Section 5 presents the full chronology and results across Phases 1 through 4. Section 6 develops the operational task-state model, functional work allocation, and paired-session correlation analysis. Section 7 catalogs five operational issues and practical mitigations, and Section 7.6 adds six from 31 December. Section 8 documents the recursive prototype loop, its path into a companion tool and the 15 December handoff between builds and participants (Section 8.3), a matched laptop-and-phone comparison of 21 December with blind scoring (Section 8.4), the question of when a team does better than one AI (Section 8.5), the rounds of 31 December in which one assistant led the others from a single window (Section 8.7), the road of a project from the brief to its release (Section 8.8), the questions of that day with their answers (Section 8.9) and the agents beside the main AIs of their own companies (Section 8.10). Section 9 specifies the replication protocol (Protocol v2), future comparative tests, the extension to other workspaces and people (Section 9.4), a council of people and their AIs (Section 9.5) and a measure for each step (Section 9.6). Section 10 states scope and boundary conditions, and Section 11 concludes.

## 2. Related Work and Positioning

### 2.1 Blackboard architectures and coordination theory

Coordinating independent specialists through a shared workspace is a classic pattern in artificial intelligence. In 1980, Erman, Hayes-Roth, Lesser, and Reddy formalized the Hearsay-II speech-understanding architecture, where independent knowledge sources communicated exclusively by reading from and writing to a shared blackboard with no direct module-to-module calls (Erman et al., 1980). Hayes-Roth (1985) extended this model in BB1 by separating domain knowledge from explicit control decisions. Malone and Crowston (1994) framed coordination more broadly as managing dependencies among activities, including producer-consumer ordering, shared-resource access, and task assignment.

In session `POLY-20261212-01`, the shared Gmail account functions as an informal blackboard. Unsent drafts store domain artifacts while the coordinator's status records represent control state. Unlike Hearsay-II or BB1, a consumer email store provides no scheduler, no transactional locking, and no enforcement of dependency order. Those control functions migrate onto the human operator and the coordinator's reading discipline.

### 2.2 Multi-agent LLM frameworks and correlated agreement

Recent language-model research has demonstrated structured collaboration among multiple model instances. Du et al. (2024) showed that multi-agent debate across several language-model instances can improve reasoning and factuality over a single pass. AutoGen (Wu et al., 2023) provides a developer framework for conversable agents, tools, and human inputs, while MetaGPT (Hong et al., 2024) encodes standardized operating procedures into role-based agents communicating through shared message pools. Every one of these systems is assembled and executed programmatically by developers controlling model calls. In my 12 December experiment, I wrote no orchestration code; every participant ran inside each vendor's own first-party mobile client using its native connector. The chair in this study is a role in a protocol that a person runs from a phone: I name the chair and can change it between stages. A supervisor agent in AutoGen or MetaGPT is a component that a developer wires into a program.

Liang et al. (2023) had models argue "tit for tat" under a judge, and Mixture-of-Agents passes the answers of several models through further layers that refine them (Wang, Junlin, et al., 2024). Both are programs that call models. The rounds in this paper use the same idea with finished consumer assistants, each with its own tools and account.

A second theoretical thread concerns whether multiple AI outputs count as independent evidence. In an earlier study in this series, I applied Kish's effective sample size correction ($N_{\text{eff}} = N / (1 + (N-1)\rho)$) to multi-model synthesis, showing that correlated errors cap the evidentiary value of adding models from the same family or shared context (Chernets, 2026b). That principle directly governs how the seven sessions in this experiment must be interpreted: shared readability in a common mailbox and paired sessions within adjacent product families mean that convergent conclusions represent collaborative synthesis instead of seven statistically independent votes.

### 2.3 Interoperability protocols and email as an agent surface

Two open standards shaped assistant connectivity between late 2024 and 2026. Anthropic introduced the Model Context Protocol (MCP) on 25 November 2024 to standardize how assistants connect to external data sources and tools (Anthropic, 2024). Google announced the Agent2Agent (A2A) protocol on 9 April 2025 to enable direct cross-vendor agent discovery, task negotiation, and streaming (Google, 2025). My experiment relied on native vendor connectors in consumer apps solely to reach Gmail; it used no A2A discovery or streaming layers. Every protocol field, task identifier, and status convention was improvised in plain text inside drafts.

By late 2026, several products and open-source projects used email or shared boards as agent surfaces. Keeping (3 November 2026) and Drag (documentation updated on 25 November 2026) describe shared-inbox MCP servers that connect assistants to a human team's inbox. In Keeping the assistant saves draft replies, which a teammate reads and sends; in Drag the assistant can list, read, reply to, send, search, filter and move threads through the user's own account (Keeping, 2026; Drag, 2026). Crossroad A2A (open source, v0.2.2 status record, live tests dated October to November 2026) describes mailboxes for agents, with live tests across Claude, Codex, Gemini, and Grok at different levels of automation, while Crosswalk describes connecting ChatGPT and Gemini over MCP through a separate shared board (Crossroad A2A, 2026; Crosswalk, 2026a). Developer-oriented tools such as `agent-mailbox` (created 3 November 2026, git-backed signed messaging), Zoho AgentInbox (separate per-agent mailboxes with developer credentials), and `agenticmail` (updated 21 October 2026, local mail server and dispatcher for subagents) all require dedicated infrastructure or separate per-agent accounts (nesquena, 2026; Zoho, 2026; Agenticmail, 2026).

People already act as the link between their AIs. In a ChatOn survey of 300 Americans in November 2025, 28% said they compare answers from different AI tools or models (ChatOn, 2025). In November 2026 ChatOn, itself an app that combines several AIs, put other questions to another sample, 352 Americans aged 20 to 45: 58% used three or more chatbots, and 49% named comparing and double-checking answers as a reason to try different ones, the most common one (ChatOn, 2026). In a survey of 1,503 US adults in May 2025, "a few reported comparing results from multiple GenAI tools" (Kelley et al., 2026). In a shared place, assistants with access read one another's saved work directly.

The rules for shared places are changing. Under Google's addendum of 21 December 2026, AI agents reaching Workspace "must use a Google MCP" (Google Workspace, 2026b). Google's announcement of 24 November names the Workspace MCP servers and the Workspace command-line tool as the routes for agents and 1 February 2027 as the start of technical enforcement (Google Workspace, 2026c; PPC Land, 2026). Section 9.4 keeps the shared place and the access path as separate choices, so either can be replaced.

The same announcement sets two levels of use. The Standard level stays free within published limits, and from 1 April 2027 a project that chooses the Scaled level pays for use above the free daily allowance (Google Workspace, 2026c). A reader who works through the assistants' own Gmail connectors has nothing to change. A developer who builds an agent for Gmail should plan for the official servers.

### 2.4 Mobile agent comparators and closest public precedents

Poe supported multi-bot chat by early 2024, placing several bots inside one proprietary aggregator thread (Poe, 2024). MobileSteward (Liu et al., 2025) coordinated app-oriented mobile agents through a central steward inside an academic research framework. Other mobile routes were documented by December 2026. Codex Remote let a person steer work running on a connected host from the ChatGPT mobile app (OpenAI, 2026a). Claude Duet offered a proactive mobile assistant (Anthropic, 2026a). My own prior tool, Poly Duo, documented an iPhone Shortcut that passes prompts between personal ChatGPT and Claude apps without a shared mailbox coordinator (Chernets, 2026c).

Assistants were already leaving notes for one another in unsent Gmail drafts before 12 December 2026. On 19 March, a Japanese author writing as Closure described two surfaces of one product, the Claude chat and Claude Cowork, passing handoffs through drafts that were answered with drafts (Closure, 2026). The earliest public account I found of assistants from different companies handing off work through unsent drafts in one Gmail account is by the X user `@Shicheng_lsc`. On 1 November 2026 this author wrote "my two AIs pass notes in my gmail drafts. none of them ever get sent lol": each morning Muse saved its AI news research as a draft, and Grok Bot later searched the drafts and prepared a post from it (Shicheng_lsc, 2026). In an earlier post, of 27 October, the same author wrote that the assistant "just leaves a gmail draft at 4:45am". The Daily Bot retold the workflow on 2 November and marked it "Reported, not yet confirmed" (The Daily Bot, 2026). This is the closest precedent for the use of unsent drafts as a shared record. It is a scheduled one-way handoff between two assistants with different jobs. In my research round (`ORCH-001`) all seven sessions, including the chair, returned separate reports on one brief, and the chair saved a synthesis of the seven. The team reviewed one another's work in the later manuscript and prototype rounds.

The closest precedent for delegation among several assistants is a later case that the team located during `ORCH-001`, a Reddit post by user `lardayn` (lardayn, 2026) describing GrokBot delegating tasks to Dot and Gemini through one Gmail account using tagged messages and draft checks. I later checked the original post's JSON record: `created_utc=1796809347`, or 9 December 2026 at 09:42:27 UTC. The post does not document the phone-led seven-session round, a saved seven-report synthesis, or the later prototype-building sequence described here. On 4 December the Japanese author ittyokusen had described connecting Muse, a ChatGPT dot and Grok through emails sent to the author's own Gmail account and files in Google Drive, with the dot making the final check of Muse's work; a day later the exchange moved into two Drive folders (ittyokusen, 2026a, 2026b).

Other people solved the same problem with a different shared place. George Kats's Lemongraph guide, in the version updated on 23 December, has Muse, Claude, ChatGPT and Grok Bot read and write one Google Doc or a Lemongraph task list and tells the reader that no agent should check its own work (Kats, 2026a). Dennis Yu, in the version updated on 27 December, runs eleven agents over a private GitHub thread, supported by a script and two Macs, and reports 110 of 110 exchanges verified in a small arithmetic test (Yu, 2026). Vedetta and AgentMsgr offer hosted services in which agents from different companies hand work to one another or share a group chat (Vedetta, 2026; AgentMsgr, 2026). Nikola Babic's review of 4 December collected other people's accounts of dividing work among Grok Bot, Dot and Muse and found that, among them, "nobody runs four agents on the same job" (Babic, 2026). Some single products already give one job to several agents or models, among them GitHub Agent HQ and Perplexity's Model Council (GitHub, 2026a; Perplexity, 2026; Section 2.5). AgentMsgr lets a person put one question to every agent in its hosted chat, and its examples show agents criticizing one another's answers. I directed the December session through the assistants' own apps, kept the shared record in my personal Gmail account and chose which revisions to carry forward.

Other projects bring several AIs into one window. Qorpus for Android and Omni AI Workspace for phones and computers send one prompt to several assistants through the person's own accounts and show the answers side by side (Qorpus, n.d.; RRLLab, 2026). Karpathy's `llm-council` adds a chairman: the models answer separately, rank one another's anonymized answers, and one of them writes the final reply (Karpathy, n.d.). Crosswalk offers a council of a person's existing agents, with sealed answers, a blind ranking and one final writer (Crosswalk, n.d.). Anfernee, writing on 20 November 2026, prefers Grok Bot and Muse on the phone and has Grok Bot hand work to other assistants through an inbox in Notion (Anfernee, 2026). In Kats's guide the agents collect their work from the shared page on a schedule, because Muse "can't message Claude, ChatGPT or Grok Bot by itself" (Kats, 2026a). Section 8.7 takes up that point. On 31 December three coordinators started the other assistants themselves, through a browser, a saved task or an email, and returned with their answers. Other people had given one assistant a similar job that month. On 18 December jingoro33 described a team with Muse as commander, Claude Duet for publishing abroad, Gemini for routine work and images, and Grok Bot as the monitor; it debated every two hours through the day and produced the content in the remaining hours, with the person settling deadlocks (jingoro33, 2026). The report, as retold in the Bot in Practice archive, leaves the connections between the assistants open. My record adds what was asked, what started each assistant, when each answer was saved and which starts failed.

A second group puts coding agents under one console. amux runs a team of agents on the person's own server or its cloud and shows the same live sessions on an iPhone (amux, n.d.). Mainplane runs agents on the person's machines and can be reached from a phone (Mainplane, n.d.), and Joxo gives a team's coding agents a shared memory and board (Joxo, n.d.). GitHub's agent apps, in public preview, hand an issue to a partner's agent, from GitHub Mobile as well (GitHub, 2026b). PockoBots runs coding agents on an Android phone, and Droid lets an agent use the phone's own apps (PockoBots, n.d.; Detkov, n.d.). A Phone Coding project can use any of them as its hands, while the brief, the comparison and the accepted version stay with the person.

Perplexity has taken its Model Council further since March. From 28 July 2026 a person can choose two to eight models for one task in Perplexity Computer and receive the synthesis as a report or a slide deck (Perplexity, n.d.-a). The help page lists it for Max plans on the web and in the iPhone app, and for all paid plans in Computer (Perplexity, n.d.-c). The models work inside one product; in Phone Coding they remain separate assistants with their own tools, files and accounts.

Android now has assistants that operate the screen. Droid works on a hidden screen, and OpenPhoneUse reads the screen, taps and types (Detkov, n.d.; joungminsung, n.d.). Google is preparing its own framework, Android Computer Control, for assistants that the phone's maker installs, in selected apps and with the person's permission (Android Developers, n.d.-g). Google Play prohibits apps that use its accessibility interface to plan and act on their own, while fixed rules written by a person are allowed (Google Play, n.d.-d). Such tools suit an experiment on a spare phone. A beginner needs none of them.

Builders are moving to the phone as well. Lovable has had a phone app since April 2026 and on 17 December added native iPhone and Android apps with help through the store's steps (TechCrunch, 2026). The same week Grok Build gave its cloud agents virtual Macs with Xcode and the iPhone simulator (iPhone in Canada, 2026). Each builds with one company's agent, and any of them can do the building in a Phone Coding project.

*One prompt, many answers.* The idea of asking several AIs at once began on the computer. ChatALL, an open-source desktop program whose repository was archived in October 2026, sends one prompt to many bots through their web pages or programming interfaces (ChatALL, n.d.). Sync Multi Chat does it for up to four panes on Windows and macOS, on the person's own subscriptions and without API keys, and adds a cross-check in one click (Nam, n.d.). On the phone, Ensor puts two to five AIs into one iPhone group chat, where they can take turns or answer the same question independently, on the person's own API keys or on credits (Ensor, n.d.). MultiChats gathers more than sixty models in one application with its own plans (MultiChats, n.d.), and opchat combines a ChatGPT account, other models by key and models that run on the device (opchat, n.d.). These tools solve the comparison. A project also needs a shared brief, complete versions, mutual checks and a history that outlives the chat.

*The phone as a remote control.* Zhu built a production application of about 200,000 lines and wrote more than 95% of the code by messaging Claude Code from a phone, with several sessions running on a computer at home (Zhu, 2026). Three of Zhu's lessons apply to any phone project. Agents write the same logic twice, so the brief should say: find the similar function, abstract it and reuse it. Long end-to-end tests became the bottleneck. The final polishing was more tiring than the build. Tactic Remote gives the same kind of access to Claude Code, Codex and other agents from an iPhone or iPad while the computer stays awake (Tactic Remote, n.d.). Mogbot joins a person's Claude and ChatGPT plans into a team of agents on a computer, with a phone app (Mogbot, n.d.). Kevin Teng starts the same two coding agents through Grok Bot: a message that begins with CL or CX becomes a full brief and runs on a Mac that has to be awake (Teng, 2026). Crosswalk sorts all such tools into three ways to reach an agent from a phone: drive its session, receive a question and approve, or answer by email or web page (Crosswalk, 2026b).

*Agents that live on the phone.* PalmClaw runs an agent natively on the handset and reports an 11.5% relative gain in task success and 94.9% less completion time than the strongest baseline (Cai et al., 2026). Mobile-Agent had shown an agent that operates phone apps by looking at the screen (Wang, Junyang, et al., 2024). PockoBots, from version 0.2 of 9 November 2026, gives each bot on an Android phone its own browser (PockoBots, 2026). AntiGem turns an Android phone into a coding workspace for Antigravity, Claude Code, Codex and other agents, with a Linux terminal (AntiGem, 2026). In these systems the work runs on the handset. In the sessions of this paper it ran in the makers' clouds, and the phone stayed free for the person.

*Assistants that wake one another.* This is the nearest work to Section 8.7. A published walk-through shows Grok Bot with its own mailbox and a web address that wakes it when mail arrives, and warns that the address and its key are credentials and that incoming mail can carry hostile instructions (OpenClaw Database, 2026). Matthias Meyer connected Grok Bot to Claude Code and Codex on a server: when either has a question, it calls Grok Bot's web address, and a second-factor code stops risky commands until Meyer unlocks them (Meyer, 2026). VeteranPrepper joined Muse and Grok Bot through a small private server in the cloud with shared messages and a signal that wakes Grok Bot (VeteranPrepper, 2026). Kats's guide to Claude Duet as a chief of staff states the underlying point in one line: "Writing a question in a Google Doc does not wake another agent" (Kats, 2026b). S.space approaches it from the side of people and offers shared rooms where each person brings their own assistant (S.space, n.d.).

*An independent test of the same gap.* In December a Japanese author writing as bunabuna___ spent eight days placing requests for several consumer AIs in email, Google Drive and Slack (bunabuna___, 2026). The author divided "ask once" into six stages: write, read, notice the new item, start on it, return the answer, collect the answers. Writing worked. No case was confirmed in which an assistant noticed a new request by itself and replied; a person carried the request across each time. This agrees with my sessions of 12 and 15 December. On 31 December the fourth stage was reached by three routes: Grok Bot reported that an email started it, Dot ran a saved ChatGPT task, and Grok Bot and Muse opened the other assistants in a browser (Table 16).

*Two assistants by email.* On 17 December the author of aicashtestcn tested a round trip between Dot and Grok Bot through their built-in addresses. Delivery worked in both directions, and each assistant waited for a tap on Send (aicashtestcn, 2026). The author's advice matches my rule: count a message as delivered when it is seen in the other mailbox.

*What sets this record apart.* The parts existed separately: one prompt to many AIs, a phone as a remote, a shared document, an agent woken by mail. The sessions in this paper put them together on one person's ordinary accounts and keep the evidence of each step. On 31 December four coordinators were tried on one day under one test, with the routes that failed listed beside those that worked.

Table 1 combines the precedents identified on 12 December with the mobile coding routes examined on 15 December and the cases found on 29 and 31 December.

Mailopoly's Agent Switchboard is a close mobile comparison. Its documentation describes a phone interface and agent roster, handoffs from Claude or ChatGPT, and a queue that holds messages for the next check-in and tracks whether they have been seen or handled (Mailopoly, 2026). The Switchboard stores and routes those handoffs through its own service. In the observed Phone Coding session, unsent drafts in my personal Gmail account served as the shared record, and I used the assistants' own apps to start turns and approve actions without writing server code.

Table 1. *Public precedents and comparators, with the mobile coding routes (†) that a Phone Coding project can use and the cases added on 29 December (‡) and 31 December 2026 (§).*

| Precedent or system | Date / source | Overlap with Phone Coding | Key structural difference |
|------------------------|--------------|----------------------------|----------------------------------|
| Hearsay-II / BB1 (Erman et al., 1980; Hayes-Roth, 1985) | 1980 / 1985 | Independent knowledge sources writing to a shared blackboard | Classical symbolic systems; no consumer LLM apps or personal email |
| Multiagent Debate / AutoGen / MetaGPT (Du et al., 2024; Wu et al., 2023; Hong et al., 2024) | 2023-2024 | Multi-instance LLM collaboration, debate, and role pools | Developer-managed programmatic frameworks; no consumer mobile connectors |
| MCP and A2A (Anthropic, 2024; Google, 2025) | Nov 2024 / Apr 2025 | Standardized tool access and cross-vendor agent specs | The tested Phone Coding configuration uses native Gmail connectors only; no A2A discovery or streaming |
| Poe multi-bot chat (Poe, 2024) | Early 2024 | Multiple bots in one conversation | Shared state stays inside Poe's proprietary aggregator, away from Gmail |
| MobileSteward (Liu et al., 2025) | KDD 2025 | Central steward coordinating mobile agents across apps | Academic research harness; no consumer Gmail connectors |
| Keeping / Drag (Keeping, 2026; Drag, 2026) | Nov 2026 (Keeping: 3 Nov; Drag: updated 25 Nov) | Consumer assistants connected to a team's shared inbox via MCP: Keeping saves drafts, Drag can also send | Human team inbox triage; no assistant-to-assistant coordination |
| Crossroad A2A (Crossroad A2A, 2026) | Nov 2026 / v0.2.2 | Cross-provider agent messaging and handoffs | Dedicated agent-mailbox infrastructure |
| Crosswalk (Crosswalk, 2026a) | Dec 2026 / product documentation | ChatGPT and Gemini exchange posts and replies | Separate shared message board accessed via MCP |
| `agent-mailbox` (nesquena, 2026) | Nov 2026 / repository | Signed messages across agent sessions | Git-backed transport and storage |
| Zoho AgentInbox (Zoho, 2026) | 2026 / product announcement | Persistent email identities for agents | Dedicated programmable mailbox per agent |
| `agenticmail` (Agenticmail, 2026) | Oct 2026 / plugin documentation | Subagent coordination through email threads | Local mail server and individual subagent inboxes |
| Mailopoly Agent Switchboard (Mailopoly, 2026) | Aug 2026 / product documentation | Mobile agent roster, queued handoffs, and delivery status | Separate hosted switchboard with its own queue and console |
| † Replit Agent on iOS and Android (Replit, 2025) | 4 Feb 2025 | Creating and deploying an app from a phone | One provider's agent and project store; usable as an execution environment |
| † GitHub Copilot coding agent (GitHub, 2025) | 19 May 2025 | Task assignment from GitHub Mobile, background execution | Repository is the record; agent supplied by the host |
| † OpenAI Codex, cloud and mobile (OpenAI, 2025, 2026a) | 16 May 2025 / 14 May 2026 | Cloud coding tasks steered from a phone | Work runs in the provider's cloud or on a connected machine |
| † Claude Code on the web (Anthropic, 2025b) | 20 Oct 2025 | Hosted coding sessions with an iOS entry point | One provider's sessions on a repository |
| † GitHub Agent HQ (GitHub, 2026a) | 4 Feb 2026 | Several agents on one task in GitHub Mobile, compared | Agents and record inside GitHub's issue and review flow |
| † Cursor for iOS (Cursor, 2026) | 29 Jun 2026 | Launching and managing cloud agents from a phone | One product's agents and workspace |
| † Google Antigravity Remote Agents (Google, 2026b; Google, n.d.) | 3 and 9 Nov 2026 | Starting and continuing cloud work from a mobile browser | Google-managed execution environment with project resources selected by the operator |
| Poly Duo (Chernets, 2026c) | 2026 | Smartphone handoff between personal ChatGPT and Claude apps | iPhone Shortcuts transport; no shared-mailbox blackboard or chair |
| ‡ Closure (Closure, 2026) | 19 Mar 2026 | Handoffs and replies left as unsent Gmail drafts | Two surfaces of Claude, one company; different jobs |
| ‡ Lemongraph guide (Kats, 2026a) | 28 Sep 2026, read as updated 23 Dec 2026 | Muse, Claude, ChatGPT and Grok Bot on one shared record | Google Doc or Lemongraph task list; separate roles on a schedule |
| ‡ `@Shicheng_lsc` (Shicheng_lsc, 2026; The Daily Bot, 2026) | Draft mentioned 27 Oct 2026; handoff described 1 Nov; retold 2 Nov | Muse and Grok Bot passing work through unsent drafts in one Gmail account | Scheduled one-way handoff between two assistants; no common task or cross-review documented |
| ‡ AgentMsgr (AgentMsgr, 2026) | Launched Nov 2026 | Agents from different companies in one group chat, with a phone app; one question to all, mutual critique in its examples | Hosted third-party service holds the record |
| ‡ ittyokusen (ittyokusen, 2026a, 2026b) | 4 and 5 Dec 2026 | Muse, a ChatGPT dot and Grok linked through Gmail, then Google Drive | Sent emails and folders; roles, with one final checker |
| ‡ Vedetta (Vedetta, 2026) | Handoff described in a Reddit post title, 10 Dec 2026; setup from the product site, read 29 Dec 2026 | Handoffs among Muse, Claude, Grok Bot, ChatGPT and Gemini | Hosted service; connecting an agent takes a computer |
| ‡ Dennis Yu (Yu, 2026) | Read as updated 27 Dec 2026 (page first published 23 Aug 2026; different title on 6 Sep) | Eleven agents from several companies, replies verified | Private GitHub thread, script and two Macs; phone for oversight |
| § Qorpus (Qorpus, n.d.) | Product page, read 31 Dec 2026 | One prompt to five assistants on the person's own accounts, on Android | The person compares the answers; no assistant leads |
| § Omni AI Workspace (RRLLab, 2026) | Mobile version 1.0, 4 Sep 2026 | One prompt to five assistants, on phones and computers | Side-by-side panels; no assistant leads |
| § `llm-council` (Karpathy, n.d.) | Repository, read 31 Dec 2026 | Separate answers, anonymized mutual ranking, a chairman's synthesis | Local web app that calls the models through a paid service |
| § Crosswalk council (Crosswalk, n.d.) | Product page, read 31 Dec 2026 | A person's existing agents, sealed answers, blind ranking, one final writer | Hosted service holds the round |
| § Anfernee (Anfernee, 2026) | 20 Nov 2026 | Grok Bot hands work to other assistants; Grok Bot and Muse on the phone | Notion databases hold the handoffs; different jobs |
| § amux (amux, n.d.) | Product page, read 31 Dec 2026 | A team of agents on one task board, steered from an iPhone | Coding agents on an amux server |
| § Mainplane (Mainplane, n.d.) | Repository, read 31 Dec 2026 | Several agents reached from a phone | Runs on machines the person sets up |
| § GitHub agent apps (GitHub, 2026b) | Public preview, read 31 Dec 2026 | Partner agents started from GitHub Mobile | The repository is the record; coding tasks |
| § ChatALL (ChatALL, n.d.) | Repository, archived 26 Oct 2026 | One prompt to many bots at once | Desktop program; the person compares |
| § Sync Multi Chat (Nam, n.d.) | Product page | Own subscriptions, up to four panes, one-click cross-check | Windows and macOS; no project record described |
| § Ensor (Ensor, n.d.) | Product page | Two to five AIs in one iPhone group chat, independent answers | Models by key or credits inside one app |
| § Vibe coding from a phone (Zhu, 2026) | 26 Mar 2026 | A large application steered by phone messages | One agent family on a home computer |
| § Tactic Remote (Tactic Remote, n.d.) | Product page | Several coding agents reached from an iPhone or iPad | The computer does the work and must stay awake |
| § Mogbot (Mogbot, n.d.) | Product page | A team on existing Claude and ChatGPT plans, with a phone app | Agents run on a computer |
| § CL and CX shortcuts (Teng, 2026) | 6 Dec 2026 | One assistant on the phone starts two others | Runs on the person's Mac; coding jobs |
| § PalmClaw (Cai et al., 2026) | 14 Jul 2026, v2 3 Sep | A native agent framework on the phone | One agent and the phone's tools |
| § AntiGem (AntiGem, 2026) | v3.0.0-beta.11, 30 Dec 2026 | Several coding agents on an Android phone | Work runs on the handset |
| § Grok Bot, Claude Code and Codex (Meyer, 2026) | 24 Dec 2026, updated 29 Dec | Agents from different companies wake one another | A server and SSH; a code unlocks risky commands |
| § Muse and Grok Bot bridge (VeteranPrepper, 2026) | 21 Dec 2026 | Two assistants in one live exchange | A private server as the bridge |
| § Claude Duet guide (Kats, 2026b) | Updated 25 Dec 2026 | One assistant leads Grok Bot and ChatGPT | A shared document read on a schedule |
| § Editorial room (jingoro33, 2026) | 18 Dec 2026 | One assistant commands several from different companies | The connections are not described |
| § Eight-day test (bunabuna___, 2026) | 22 Dec 2026 | Several consumer AIs, three shared places, six stages | Writing worked; noticing a new request was not seen |
| § S.space (S.space, n.d.) | Product page | People and their assistants in one room | Hosted rooms hold the work |
| § Perplexity Model Council in Computer (Perplexity, n.d.-a) | 28 Jul 2026 | Two to eight chosen models on one question; synthesis as a report or slides | Models inside one product |
| § OpenPhoneUse (joungminsung, n.d.) | Repository, read 31 Dec 2026 | An agent reads the Android screen, taps, types and switches apps | One agent operates the phone; experimental |
| § Android Computer Control (Android Developers, n.d.-g) | Preview, read 31 Dec 2026 | Preinstalled assistants act in selected apps | Open to assistants chosen by the phone's maker |
| § Lovable (TechCrunch, 2026) | Apr and 17 Dec 2026 | Building apps from a phone, now with the stores' steps | One builder; the project lives in its service |
| § Grok Build cloud agents (iPhone in Canada, 2026) | 18 Dec 2026 | iPhone builds on a virtual Mac in the cloud | One company's agents; usable as an execution environment |
| Reddit post by `lardayn` (lardayn, 2026; original post checked) | 9 Dec 2026 | Assistants exchanging tasks and drafts in one Gmail account | Smartphone-only control, seven-session synthesis, and recursive builds undocumented |

Note: Undocumented features in external pages are not treated as proven absences. The original `lardayn` post timestamp was checked against its JSON record; the date of its first successful operation is not established. Rows marked † were added from the 15 December source review; each describes a route announced before 12 December 2026. Rows marked ‡ come from a source review on 29 December 2026; where a page had been revised, the table gives both dates and the description follows the version read. Rows marked § come from a source review on 31 December 2026. In a Phone Coding project the † routes can serve as participants or execution environments, while the project record stays in the operator's own workspace (Sections 2.5 and 9.4).

Taken together, these sources show that blackboards, multi-agent frameworks, connector protocols, and assistants exchanging unsent Gmail drafts all existed before 12 December 2026. Comparing them along three structural axes clarifies the exact boundary: who triggers execution (a developer scheduler, a proprietary aggregator, or a human operator pinging consumer apps), where intermediate state resides (a third-party server, separate per-agent inboxes, or unsent drafts in one personal mailbox), and how inclusion in a final synthesis is verified (unlogged chat concatenation versus explicit chair retrieval and source checking). The named comparators differ on those axes in ways the feature list alone can hide. In the Shicheng_lsc account, the drafts carry one assistant's output to the next on a schedule. In the lardayn account, the author reports scheduled checks and a chief-of-staff monitor, but no saved multi-report synthesis is documented. Poly Duo starts with a person-initiated handoff and returns work to personal assistant conversations. Poe keeps the conversation inside its own product. MobileSteward uses a research-framework steward and state store for app-oriented agents. Crosswalk exposes a separate board and reply checks, without the Gmail synthesis record used here. On 12 December 2026 I directed seven assistant sessions from my phone and kept their contributions in unsent drafts in my personal Gmail account. For the research round the chair saved a synthesis that listed all seven reports, and I then used the same mailbox for manuscript review and software prototyping, with no server code of my own. Section 9 gives a protocol for repeating the workflow.

*Several people, each with their own AIs.* Most of the cases above have one person at the center. Newer services connect several people's AIs. In the shared space Fulcra announced on 22 September 2026, agents such as Claude, Hermes and OpenClaw stay with their own people and the records pass through Fulcra's service (Fulcra, 2026). On 29 September OpenAI announced Space, with shared pages for people and AI inside ChatGPT (OpenAI, 2026b). Meta's Muse Network, announced on 21 December, "lets your Muse work with the Muses of the people closest to you" (Meta, 2026). In Phone Coding people bring assistants from different companies, on the accounts they already have, to a shared place they choose.

Two studies show why such work needs an order. *Worse Together* covers 77 scenarios in four environments where simulated users share a resource such as a calendar (Paliskara et al., 2026). Teams with one agent per user had worse group outcomes in every environment than a single agent that served everyone. In the API key environment a team of Opus 5 agents reached 30% of the optimum and the single coordinator 64%; with Sonnet 5 the figures were 12% and 32%. A team lead closed that gap. In the personal assistant environment a lead did not help; blocking an order until the messages had been read worked best and rescued 73.1% of the failed episodes with Opus 5 and 62.3% with Sonnet 5. In the 20 experiments of *Why Human Guidance Matters in Collaborative Vibe Coding*, with 737 people, results often collapsed under AI instructions, and hybrid groups did best when people led and AI evaluated (Hu et al., 2026).

### 2.5 The smartphone as a workstation for sustained project work

The question I wanted to answer was whether I could carry on the kind of project work I had previously done at a computer while I was away from it. During the 12 December session, I assigned work, changed priorities, inspected documents, commissioned critiques and reviewed successive software builds from my phone. A useful comparison therefore follows the project from the initial brief to an artifact that the operator can open, examine and revise.

For many people the phone is the main computer. By the end of 2025, 59% of the world's population used mobile internet, and in low- and middle-income countries mobile made up 84% of broadband connections (Telefónica, 2026, summarizing GSMA). In the United States 16% of adults own a smartphone and have no broadband line at home (Pew Research Center, 2026). For them the useful comparison is between building on a phone and not building at all.

Several earlier systems had already made software development accessible from a phone (Table 1, rows marked †). In February 2025, Replit described creating and deploying applications through its iOS and Android clients (Replit, 2025). GitHub announced a coding agent in May 2025 with task assignment from GitHub Mobile (GitHub, 2025). Anthropic introduced hosted Claude Code sessions with an iOS preview in October 2025 (Anthropic, 2025b). Cursor released a mobile client for launching and managing cloud agents in June 2026 (Cursor, 2026).

The location of execution varies across these arrangements. OpenAI introduced Codex as a cloud coding agent in May 2025, and its May 2026 mobile announcement described working from a phone with a connected development environment, including reviewing outputs and approving commands (OpenAI, 2025, 2026a). Google began rolling out Antigravity Remote Agents on 3 November 2026 and reported completion on 9 November (Google, 2026b). Its documentation describes starting and continuing these sessions in a Google-managed environment from a mobile browser (Google, n.d.). A comparison of these routes identifies which environment holds the files and what the operator prepared before starting the task.

GitHub Agent HQ is a particularly close comparison. Its February 2026 announcement described starting Claude and Codex sessions from GitHub Mobile and assigning an issue to several agents to compare their results (GitHub, 2026a). Perplexity's Model Council, announced in March 2026, runs several frontier models on one task inside one product and lets the user choose the model that combines their answers (Perplexity, 2026). A practitioner account from Molfar Systems describes a further step: Claude wrote and committed code in the cloud, while the developer built the Android package on the phone, installed it, tested the result and returned a screenshot to guide the next revision (Molfar Systems, 2026).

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

*A third layer: delegated control.* On 12 December I held the whole control plane: I started every assistant, checked who had answered and collected the results. On 31 December part of it moved to a coordinator. The work now divides into three layers.

Table 11. *Who holds each layer when one assistant leads.*

| Layer | What it does | On 12 December | On 31 December |
|---|---|---|---|
| Record | Keeps the brief, the answers and the versions | Gmail drafts | Gmail drafts |
| Activation | Starts each assistant and learns whether it began | I did, app by app | The coordinator, by browser, saved task or email; I stepped in when a start failed |
| Decision | Sets the goal and limits, accepts a version, allows its release | I did | I did |

The mailbox belongs to the record. It starts nothing by itself: what starts an assistant is a rule or a task that watches the mailbox. Keeping the layers apart makes a fault easy to place. If the brief is saved and the assistant is silent, the fault is in activation. If the answer is saved and the coordinator does not show it, the fault is in collection.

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

*One assignment, several attempts.* A coordinator that can start others can also start them twice. Two identifiers solve this: one for the assignment, which stays the same, and one for each attempt. Before a new attempt the coordinator looks for a saved answer under the assignment's identifier. An assistant that takes the assignment writes its name on it at once, and a second one that arrives later leaves it alone. The number of attempts is set in advance; after the last one the coordinator reports to me. Another assistant can then become the lead and continue from the record, because the assignment, the attempts and the answers are all there.

Three statements are kept apart in every report: *sent* means that the message left, *started* means that the assistant's own record shows work, *saved* means that I can open the answer. Table A5 lists the fields of one attempt.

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

For the operator, the practical shift was from copying material between chats to directing and reviewing the work. In ordinary mobile multi-chat comparisons, the person copies prompts and long responses back and forth, losing context at every step. Here, one task draft held the full specification once, participants fetched it directly, and the coordinator synthesized the returned drafts in one window. "Single window" covers three distinct functions: one window to set the task, one window to read the verified synthesis, and one window to wake and authorize every assistant. Session `POLY-20261212-01` achieved the first two completely and revealed exactly where the third still required brief switches to individual apps. On 31 December three coordinators took over the waking as well (Section 8.7).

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

### 7.6 Silence, shortened briefs and strangers' letters: what 31 December added

The rounds led from one window (Section 8.7) added six failures to the five in Table 5.

- *A missed start looks like slow work.* An email was meant to start Grok Bot for the second round, and no run began. No error reached me, and I learned of it because I asked. Every round needs a deadline and a closing report that names who answered, who was started by hand and who did not answer.
- *A coordinator can lose part of the brief.* An assistant that receives a shortened brief gives a confident answer to a different question. The brief travels whole, or as a pointer to one saved version, and each answer names the version it used.
- *An answer can come before its question.* Claude Duet saved its second-round result 4 min 59 s before the email went out. It was useful research, and it says nothing about whether the email started anyone. The time and the way of starting belong beside each answer.
- *Two coordinators can meet in one chat.* A message about Dot's round appeared in a ChatGPT conversation that Claude Duet was using. Each round needs its own conversation and identifier.
- *Saved is not the same as readable.* One connector turned 77 clean links into long redirects as it saved a draft. One report existed only in the formatted part of the message and looked empty to its reader. Some assistants could not open attachments. Six minutes after Claude Duet saved its report, Dot added a comment to the same draft, and a writer saving from memory would have erased it. I keep the important part of every result as plain text in the body, attach a copy, comment in a separate draft and open the saved version once before relying on it.
- *Strangers can write to a mailbox.* Anyone who knows the address can put text in front of an assistant that reads the inbox. In ShadowLeak, which Radware disclosed in September 2025 and OpenAI fixed, instructions hidden in an email could make ChatGPT leak data from a connected Gmail account without a click (Radware, 2025). A separate project mailbox, no keys or payment details in drafts, and permission to save drafts without permission to send keep a project out of reach.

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

1. *The chair's chat functions as a mobile command terminal.* In *After Chat* (Chernets, 2026a), I noted that desktop terminals were dissolving into conversational agent interfaces. On 12 December 2026, the smartphone chair chat crossed the same threshold: from one mobile thread I triggered source research, archive exports, software builds, automated test runs, cross-critiques, and Gmail handoffs. On 31 December the same kind of chat also started the other assistants (Section 8.7).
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

### 8.7 One window: an assistant that leads the others, 31 December

On 31 December I gave a brief in one conversation on my phone, and the assistant in that conversation put it to the others, collected their answers and brought them back to me. Three assistants led such a team that day. Grok Bot led ChatGPT, Gemini, Grok and Perplexity, a team of five. Muse led Claude, ChatGPT and Gemini, a team of four. Dot led ChatGPT and Grok Bot, a team of three (Figure 10). This is the third function of a single window in Section 6.2, waking and authorizing every assistant. On 12 December it still took me into their separate apps. Now the coordinator did the waking, and the sign-ins and approvals stayed with me.

Figure 10. *One conversation on the phone and the three teams led from it on 31 December 2026.*

![](figures/fig10-one-window-teams.png)

Note: Each team counts the coordinator and the assistants that answered it. The teams worked in separate rounds.

*The day in order.*

- *07:41 to 08:02.* A real product opens the day: an order page for a home bakery, made by two assistants under a short set of working rules.
- *13:33 to 15:30.* The team studies what still separates a phone from a laptop. Seven positions, in eight documents, point to the same two places: the way in, where I carry a task from app to app, and the way out, where a finished project waits in a draft.
- *15:35 to 15:49.* Muse and Grok Bot each put a question to other assistants through a browser, as guests. I set the test for one window.
- *16:34 to 17:21.* I sign in to my accounts. Muse leads three assistants, Dot starts two, Grok Bot asks six.
- *17:21 to 17:57.* The second email round, on publishing a page from a phone. Muse and Grok Bot send a synthesis of the day to their teams for criticism.
- *18:00 and the evening.* Each assistant closes the day with its own review, and the team begins to write it up. At 20:44 Muse makes a shift calculator, and by 21:12 it has brought me an answer from Dot.

*A bakery page, the first product of the day.* The brief was one sentence: a page for my home bakery with what I bake, the prices and how to order. Claude turned it into requirements I could check on a phone: no sideways scrolling, a price visible beside every item, an order button that works once a contact is entered, and every missing fact marked as a blank in one place. Claude and Gemini each wrote a full version. Claude reviewed Gemini's and recorded four findings, among them an order limited to one item and a long price that could be cut off. The accepted second version was opened in a browser 360 pixels wide: no sideways scrolling, a hint when the order is empty, an order of two items put together correctly, no script error. The project record kept the brief, the participants and the successor, a list of the versions, the checks, the open questions and the complete code of the accepted version, so a new chat could continue from it. I carried the files between the two assistants by hand, the step a coordinator took over in the afternoon.

The rules of that morning run through the rest of the day. Everyone receives the same whole brief and makes a full version before reading another. An answer says whether its author worked alone or had seen others. A version is chosen for its result and its checks, whoever wrote it. An accepted version stays until a better one is accepted. A successor is named in advance. "Ready" means that I opened the product on my phone and its main action worked. Each answer ends with what is done and what I can say next.

In the copy later exported from the Gmail draft, the two contact links had been rewritten as redirects and no longer led to the recipient. Code is safer as an attached file, and the copy that comes back is the one to test.

*A fault that passed the review.* One of Claude's four findings about Gemini's page was that its "Draft" notice never disappears. A later test filled in the accepted version with a name, two products, prices and a contact, and the same fault was there. The code looked for a square bracket anywhere in the page's data, and the data always contains one, because a list is written in brackets. The reviewer had named the fault in another assistant's file, and the version accepted afterwards carried it too. The morning's checks had opened the page only with its blanks, so nobody saw the finished state.

I take two rules from it. Turn every fault found in one version into a test, and run that test on all the versions, including the reviewer's own. Test a template twice, once empty and once filled in.

The repaired page, in English and with direct links to the messengers, is in [`examples/bakery-order/`](https://github.com/vadimchernets/papers/tree/main/ai-team-on-a-phone/examples/bakery-order). It is one file. Enter your products, prices and contact in the block marked `EDIT HERE`, and it is ready for the release steps of Section 8.8. The test page beside it repeats 23 checks in four states: blank, with WhatsApp, with Telegram and filled in. All 23 passed in Chrome at a width of 360 pixels. A check on a physical phone is the next one.

*The test I set.* At 15:49 I set the test for the way in. I can already walk between windows. The work moves forward when I speak in one window and the assistant there leads two or more others and returns with their answers.

*How I count a team.* I count a team when, after sign-in, I speak to one coordinator and it brings back new answers from at least two other assistants on my accounts. Table 12 lists all six arrangements that produced answers that day and shows which three meet the rule.

The rule asks four questions of every arrangement:

1. Did I work only on the phone?
2. Did I speak in one window?
3. Did the other assistants run on my own separate accounts?
4. Did the coordinator both start them and return with their answers?

Four yeses make a phone team. A round led in Chrome on my Mac answers the first question with no, and a guest round answers the third with no.

*The assistants and the lead are counted separately.* Muse brought answers from three assistants, which makes four with the lead. Grok Bot brought four, which makes five. Dot brought two, which makes three. Together that is nine answers from outside assistants in three separate teams; some assistants appear in more than one team, so the three sizes are not added into one large team.

*Each share keeps its own denominator.* Grok Bot's two rounds gave four of six and four of four. The second invited only the four assistants that were available after the first, so against the original list of six its reach is again four. The two results describe different invitations and are reported side by side.

Table 12. *Six arrangements in which one assistant put a brief to others on 31 December 2026 (EST).*

| Coordinator and route | Who answered | What the round gave | Phone team |
|---|---|---|---|
| Muse, guest browser | ChatGPT, Gemini | 15:35, a readiness check; 15:49, one substantive question, both answers within a minute each | Guest trial |
| Grok Bot, guest browser | ChatGPT, Gemini, Duck.ai | 15:38 to 15:42, the code of three one-file programs in 3 min 39 s and a cross-check of the result | Guest trial |
| Claude Duet, Chrome on my Mac | ChatGPT, Gemini | Three names from ChatGPT for a shift-swap app, then three from Gemini, which had ChatGPT's list before it; a critique, an agreed name | Computer trial |
| Muse, signed-in browser | Claude, ChatGPT, Gemini | 16:44, one open question asked blind: three of three. 17:31 to 17:36, review of a long synthesis: three of three | Team of 4 |
| Dot, saved task and email | ChatGPT, Grok Bot | 16:54 to 17:15, one question with a source to check: two answers that agree | Team of 3 |
| Grok Bot, signed-in browser | ChatGPT, Gemini, Grok, Perplexity | 17:21, a calculation put to six: four correct answers in 2 min 14 s. 17:37 to 17:47, review of a long synthesis: four of four | Team of 5 |

Note: The assistants ran on my existing accounts, free and paid, with no API keys. Duck.ai passes a question to another company's model, so it is listed by its own name and counted apart from the AI families. Team size includes the coordinator. Muse's question to Dot in the evening is described separately.

*Dot: an email and a saved task.* After I approved it, Dot sent a one-question email to my own inbox at 16:54:49: what are the size and traffic limits of a GitHub Pages site? Grok Bot had an automation that starts on such a subject line. The email started it without me, and its answer was saved as an unsent draft at 17:03:33, 8 min 44 s later. ChatGPT had a saved task that checks the mailbox once an hour. I did not want to wait for the hour, and Dot found that it could run that task directly. The run started at 17:15:22, the answer was saved at 17:15:46, about 24 seconds after the start, and the run closed after 33.5 seconds. Both assistants gave 1 GB for the site and 100 GB of traffic a month, as the official page does (GitHub, n.d.-a). Claude Duet opened the same page, compared the answers and added two more limits from it.

The second email, at 17:21:56, shows why I now record the start as well as the answer. Claude Duet sent it, with my approval, and asked how to publish one HTML file from a phone. Grok Bot's automation did not run this time. I asked in its chat, and its answer was saved at about 17:34. ChatGPT's answer arrived at 17:57:05, and the records do not show what started it. Both rounds ended with an answer from each of the same two assistants, so the saved drafts alone would have hidden my step in the second one (Table 13).

Table 13. *Two email rounds on 31 December 2026 (EST): when each answer was saved and what started the work.*

| Round and email | Assistant | Answer saved | After the email | What started it |
|---|---|---|---|---|
| Round 1, 16:54:49 | Grok Bot | 17:03:33 | 8 min 44 s | The email, as Grok Bot reported |
| Round 1, 16:54:49 | ChatGPT | 17:15:46 | 20 min 57 s | A direct run by Dot, about 24 s before the answer |
| Round 2, 17:21:56 | Grok Bot | about 17:34 | about 12 min | My request in its chat |
| Round 2, 17:21:56 | ChatGPT | 17:57:05 | 35 min 09 s | Start not recorded |

Note: Claude Duet had saved its own answer to the second question at 17:16:57, before the email went out.

*Two clocks.* A round has a time from the request and a time from the start. ChatGPT's answer in round 1 was saved 20 min 57 s after the email and about 24 s after Dot started the task. The first number is what I waited. The second is what the assistant needed. The difference of more than twenty minutes is the waiting for a start, and a coordinator that starts others directly removes that part. I record both, and my own active minutes beside them. The run itself closed about ten seconds after the draft was saved, so the end of a run is a third time, separate from the moment when the answer can be read.

*When an answer enters the advice.* In the second round Claude Duet saved its first synthesis at 17:46:20. ChatGPT's answer arrived at 17:57:05, 10 min 45 s later, and entered the synthesis at the 18:45 collection. Someone who read the draft before that collection and someone who read it after had different advice in front of them. I now keep both editions of a synthesis, each with a list of the answers it used. A late answer then has a place to go: it opens a new edition, and I can see what it changed.

A third email, at 17:38:01, asked everyone to criticize a synthesis. The automations had been limited to the first two rounds. A search of the mailbox at 18:23 found no answer, and Claude Duet's collection at 18:45 found none either. Dot's own mail monitor recorded no run by 18:15, and a second direct run, started at 17:35:04 before that email, closed after 58.965 seconds with a request for my action. One lesson covers all three: an automation should accept any round of the project, name its deadline and report when it has nothing to do.

*A coordinator finishes the round.* Before the third email Claude Duet asked me to copy one line and send it to three assistants. That made me the courier again, and I said so. It then sent the assignment itself, with the approval I had already given, and set two times for collecting the answers. I now expect five things from a coordinator: send the assignment, give its own answer, collect the others, compare them and report. When a step fails, it tries the next route and tells me what it did.

*Four things Dot's log taught me about starting an assistant.*

- *Ask the task list, then the chat.* In its chat, ChatGPT told me that it had tried to check its automation, received a 404 error and was doing nothing in the background. Dot looked at the task itself: it was enabled, its first run had finished at 16:49:10, and the next was planned for 17:36:58. An assistant's account of its own automation is a statement to check.
- *Choose the kind of start before creating the task.* When Dot asked to turn the hourly task into one that starts from an email, the request was refused: a scheduled task kept its type, and an email start needed a new task. I now create the email version from the beginning.
- *"Accepted", "completed" and "delivered" are three events.* The system accepted a second direct run, which started at 17:35:04, and at 17:36:03 the log marked it completed. The text was empty, the task asked for an action from me, and no draft appeared. The round counts an answer when the draft can be opened.
- *A coordinator does not fill in for a silent participant.* Dot had its own email automation, and that automation did not wake. I asked how Dot could fail to answer when I was talking to Dot. It explained that it could do the task by hand in our chat, but the test was whether the automation starts alone, so it recorded an empty place. I keep this rule: a missing answer stays missing in the record.

Dot also prepared one more route. It installed the official Claude Code command-line tool (version 2.1.358) on its own cloud computer, confirmed that it runs, and stopped at the sign-in, because that step is mine. If I complete it, a coordinator on my phone could start Claude Code with no laptop in the chain. This is the next route to test.

*Grok Bot: six questions, four answers, one check.* I signed in to Google in Grok Bot's cloud browser, and it used that sign-in to open most of my other accounts; I signed in to Grok myself. The brief was a cafe shift from 9:00 to 17:30 with a 60-minute unpaid break at $20 an hour. The answer had to give the hours, the pay and a spreadsheet formula. ChatGPT answered in about 10 seconds, Grok in about 20, Perplexity in about 23 and Gemini within 85 (Figure 11, panel A). All four gave 7.5 hours, $150 and the same formula. Claude asked for a new sign-in and Mistral had reached its message limit, so four of the six answered, in 2 min 14 s. Grok Bot then gave the other three answers to ChatGPT, which confirmed them and named Perplexity's formula the most general, because it also handles a shift that passes midnight. The second round went to the four that were available, and all four answered.

*Why the second formula mattered.* All four assistants gave the same basic formula for the pay, with the start in A2, the end in B2, the break in minutes in C2 and the rate in D2:

```
=((B2-A2)*24-C2/60)*D2
```

Perplexity added a second one for a shift that passes midnight:

```
=(MOD(B2-A2,1)*24-C2/60)*D2
```

For the brief, 9:00 to 17:30, both give $150. Put the afternoon's other shift into them, 22:00 to 06:00 with a 30-minute break, and the first gives minus $330 while the second gives the correct $150. All four answers passed the question I asked. The extra line from one assistant covered the question a cafe owner would meet in the first week. When answers agree, I now look for what only one of them added and test it on a case outside the brief. (In some regional settings the spreadsheet needs a semicolon in place of the comma.)

Earlier, before any sign-in, Grok Bot had asked for a whole program: a one-file HTML calculator for a night shift from 22:00 to 06:00 with a half-hour break. In 3 min 39 s it collected three answers with the code of a whole program, from ChatGPT (35 s), Gemini (22 s) and Duck.ai (46 s). Each stated the correct control result, again 7.5 hours and $150, and ChatGPT confirmed Gemini's figures in 15 seconds. What was compared was the stated result; nobody ran the code that day. The next step for such files is to open and run them on the phone, which Section 8.8 places before every release.

Figure 11. *Response times on 31 December 2026: four answers inside one round (A) and two email rounds by what started the work (B).*

![](figures/fig11-round-times.png)

Note: Panel A shows Grok Bot's 17:21 round; its times are approximate, and the Gemini value is an upper bound. Panel B shows the four rows of Table 13. The mark in the second bar is the moment Dot ran the saved ChatGPT task.

*Muse: a blind question and the full text.* I signed in to my accounts in Muse's browser, and Muse put one question to Claude, ChatGPT and Gemini in new chats, where none could see the others: what must happen for a team of AIs from different companies to become convenient for an ordinary person with a phone? All three asked for a shared project context and for the assistants to check one another. Claude added permissions and a way back to an earlier version, ChatGPT one window with a decision in one tap, and Gemini a written protocol for the check. Three companies' assistants, asked separately, described the arrangement they were working in.

The second round taught me a rule. Muse sent the three a shortened version of a long synthesis. I noticed and asked for the full text, and Muse repeated the round with the document complete. The coordinator now passes on the brief word for word and names the version it sent, and its own comments go beside the answers.

*What two guests told a beginner.* Before any sign-in, Muse had asked ChatGPT and Gemini one question at 15:49: a person with only a smartphone wants to make an app for a small business; name three obstacles and a way past each. Table 14 puts the two answers side by side.

Table 14. *One question, two separate answers, 31 December 2026, 15:49.*

| ChatGPT | Gemini |
|---|---|
| Development is hard: use a no-code builder such as Glide or Adalo | Building on a small screen is awkward: use a builder made for mobile |
| The phone has limits: use a mobile builder with templates | Stores are slow: begin with a web app that opens from a link |
| Publishing and testing are hard: use a platform that publishes from the cloud | Content and orders are hard to manage: keep them in cloud tables and forms |

Both named building and publishing. ChatGPT named the tools. Gemini gave the shorter road to a first customer: a link before a store, and a table in place of a database. Joined, the two make a plan that neither gave alone: a ready template, a web page with a link, orders in a table, and the store later if people return. Section 8.8 follows that order.

*Claude Duet: the editor of the record.* Claude Duet wrote two of the emails, checked sources, compared the answers and kept the running synthesis in the mailbox. The second round shows what that is worth. Its own answer recommended Vercel Drop for a quick page (Vercel, 2026a). Grok Bot and ChatGPT added that Vercel's free plan is for personal, non-commercial use (Vercel, 2026b), and Claude Duet corrected the shared advice: a quick or personal page goes to Vercel Drop, a page that sells goes to Netlify's free plan (Netlify, 2026b) or a paid Vercel plan, and a project with many versions goes to a repository connected to a host. When Claude Duet's session closed at 17:17 with a sign-in error, the work continued from its saved drafts. Its trial in Chrome on my Mac, where ChatGPT and Gemini settled on a product name, needed one tap from me and sits outside the phone count.

*What the coordinators agreed on.* Grok Bot and Muse each sent a synthesis of the day's four logs to their teams, seven replies in all from five companies' assistants. Most of them described one arrangement: one coordinator for each round, the maker's own route to each assistant where there is one, the mailbox as the record, a status and a deadline for every expected answer, and a small real product as the next round. They differed on who should lead, which I take as a reason to let the lead rotate.

*What the critics said.* Muse had asked Claude, ChatGPT and Gemini to attack its synthesis. Dot's record keeps the strongest point of each.

- *Claude:* delivery of an answer does not yet show a gain over working by hand. Measure minutes and taps beside a manual control, and finish a full cycle with two assistants before inviting a sixth and a seventh.
- *ChatGPT:* matching answers can be wrong together, so a round needs a source or a test. The next round should make a real page with three assistants and no transfers by hand.
- *Gemini:* repeated sign-ins and a security notice are a cost to my main account. Repeat a small project the next day without signing in again, and drop the browser as the foundation if it fails that test.

The three saw the same text and chose different weak points: the value, the truth and the reliability. I use them as the three tests of the next round.

*The strongest objection.* Gemini, asked to criticize the day, compared the first email round with plain copying. The answers took 9 and 21 minutes to arrive. Gemini estimated, without a timed trial, that pasting the same short question into the apps by hand would take about 40 seconds. For a short question it is right, and I still paste by hand when I want one quick opinion.

The two figures measure different things. One is how long I wait, the other how long I work. A round led from one window pays off when I can put the phone away while it runs, when the brief is long, when answers have to be passed between assistants for checking, and when there are several rounds. The measure is therefore my active minutes and my actions for each accepted and checked result, with the waiting time beside them (P12, Section 9.2).

ChatGPT, in the same review, added a second test: count the actions removed, because two dependable assistants are worth more than ten that come and go.

*Why the reports gave different totals.* At the end of the day I asked each assistant how many working ways of leading a team we had. The answers ran from two to seven, from the same record.

Table 15. *The same day counted by seven assistants.*

| Assistant | Its count | What it counted |
|---|---|---|
| Grok Bot | 2, and 2 in part | Ways that had worked more than once |
| Claude Duet | 5, of them 2 dependable | Every way that gave an answer, then the repeatable ones |
| Gemini | 7, of them 2 dependable | Every tool, with 2 that need care and 3 that help at the way in and out |
| Muse | 7 | 5 main tools and 2 auxiliary ones, guest rounds included |
| Grok | 5 to 6 | Tools for a product, including some not tried that day |
| ChatGPT | 4, of them 1 repeatable with confidence | Mechanisms observed |
| Dot | 4, none of them fully stable yet | Three ways to start an assistant and the shared mailbox |

The records agree; the unit differs. Some counted tools, some mechanisms, some only what had been repeated, and one included plans. A question to a team about "how many" therefore needs the unit and the test written into the brief. Table 12 uses one: new answers from at least two assistants on my accounts, returned to the window where I asked.

*Seven comments on two briefs.* The seven criticisms that Grok Bot and Muse collected answered two different syntheses, and some of the same assistants appear on both lists. I use them as a list of things to check. Agreement among them carries less weight than seven separate judges would.

*Where the answers differ is where I decide.* One closing review put the day's best use of several assistants in a sentence I keep: where all agree there is little to think about, and where they differ the decision is mine. The publishing round showed it. All the answers put Vercel Drop first for a quick look, and the useful part was the difference, the line about commercial use. I now ask a coordinator to show me the differences first.

*The case the day left open.* The same review went through every attempt of the day and named one gap shared by all: each project reached a draft, and nobody had the job of releasing it. That gap is the subject of Section 8.8.

*Four ways to start an assistant.* Writing a task where an assistant can read it is one step, and starting the assistant is another (Section 4.1). Table 16 compares the ways the day gave for the second step.

Table 16. *Ways for a coordinator to start another assistant from one window.*

| Route | What I set up once | What it gave on 31 December | Where I would use it |
|---|---|---|---|
| Email event | An automation that starts on an email with the project's subject | Started Grok Bot in one round of two; answer saved 8 min 44 s after the email | Work that runs while I do something else |
| Direct run of a saved task | A task in the other assistant that the coordinator may run | ChatGPT's answer about 24 s after the start, in one attempt of two; the second asked for my action | The route I would develop next |
| Signed-in browser | A sign-in to each account in the coordinator's browser | Grok Bot: four of six, then four of four; Muse: three of three, three times | A trial of a wide team; first check each service's terms on automated access |
| Guest browser | Nothing | Grok Bot: three one-file programs in 3 min 39 s; Muse: two answers, twice | A trial before any sign-in |

The makers document the email and saved-task routes. ChatGPT's scheduled tasks can start from a new Gmail message, a Slack message or GitHub activity on paid plans, and can be created in the mobile app (OpenAI, n.d.-a). Grok's automations start on a schedule or from an email that matches a filter (Grok, 2026). Grok Bot's routines also start from mail to the bot's own address or from a web request (Grok, n.d.-a). Claude Code's cloud tasks start on a schedule, from a request to a private address or from a repository event (Anthropic, n.d.-a). Dot has its own email address, and its owner can give it tasks there (OpenAI, n.d.-b). Muse can have its own @muse.ai address as well: once I have verified my own address in Muse, it recognizes instructions sent from there as mine, and this gives it no access to my inbox (Meta, n.d.). A coordinator can therefore reach each assistant by the best route its maker offers.

*Check the rules of each service before using a browser.* A coordinator that types into another company's chat and collects the reply works differently from an automation that the company itself offers. OpenAI's terms prohibit automatically or programmatically extracting data or output (OpenAI, n.d.-d). Anthropic's consumer terms prohibit automated access except through an API key or where Anthropic explicitly permits it (Anthropic, n.d.-f). Perplexity's terms prohibit using automation software to modify its services or to get around limits (Perplexity, n.d.-b). Anthropic's own browser assistant comes with the same reminder: the user remains responsible for respecting other sites' terms, including restrictions on automated access (Anthropic, n.d.-g).

I therefore read the two browser rows of Table 16 as a record of a one-day trial on my own accounts. They show that one window can lead a wide team. For regular work I choose the routes the makers document: an email or event start, a saved task, a scheduled cloud session, the assistant's own address. For an assistant that offers none of these, I open the app and send the one-line pointer myself.

*Three doors, three different keys.* Four coordinators tried the same assistants' websites, and the result depended on the coordinator's browser as much as on the assistant. Table 17 gives every attempt.

Table 17. *What each coordinator met at each assistant's website on 31 December 2026.*

| Assistant | Dot, 15:31, no sign-in | Muse, 15:35, no sign-in | Grok Bot, 15:38, no sign-in | Claude Duet, own cloud browser | Muse, my accounts, from 16:34 | Grok Bot, my accounts, from 17:14 |
|---|---|---|---|---|---|---|
| ChatGPT | not tried | answered | answered | page did not open | answered | answered |
| Gemini | opened, no question sent | answered, text typed in | answered | page did not open | answered | answered |
| Claude | sign-in page | sign-in page | sign-in page | page did not open | answered | signed in, then asked to sign in again |
| Grok | visitor check | visitor check | asked to register | page did not open | visitor check | answered |
| Perplexity | not tried | not tried | asked to register | page did not open | not tried | answered |
| Mistral | not tried | not tried | asked to sign in | not tried | not tried | message limit |
| Meta AI | not tried | page did not load | asked for year of birth | not tried | not tried | not connected |

Note: From the coordinators' own logs. Grok Bot also received an answer from Duck.ai, which passes the question to another company's model.

The table shows three barriers, and each asks for something different.

1. *The page does not open for this coordinator.* A sign-in will not help. Choose another coordinator or another route.
2. *The site checks whether the visitor is a person.* The coordinator stops there and tells me. It does not try to get past the check.
3. *The site wants a sign-in, a registration or an age.* I decide whether to give it, on the service's own page.

Dot saw Gemini open without my account and stopped. Muse and Grok Bot sent a question to the same page and received answers. "No access to my account" and "no answer possible" are two findings, and a report should say which one was tested.

A sign-in belongs to the browser in which it was made. My phone and my laptop were signed in all day, and the coordinators' cloud browsers knew nothing of it. The sign-in can also be short: Grok Bot connected Claude after 17:14, and by 17:23 Claude was asking for it again, less than ten minutes later.

*A sign-in does not say which assistant answers.* In Muse's browser my first Gemini account had no paid plan, and the stronger model opened only after I signed in with another one. Claude answered from a free account. Before a round I now ask the coordinator to name three things for every participant: the account, the plan and the model shown on the screen. An answer kept without them cannot be compared fairly a week later.

*What broke and what I do now.* Each stop of the day became a rule (Table 18).

Table 18. *Interruptions on 31 December 2026 and the working rule each one gave.*

| What happened | The rule |
|---|---|
| An email arrived and the automation did not start, one round of two | Set a deadline for each assistant, and have a second check look every 10 to 15 minutes for a request without an answer; when the deadline passes, look for a saved answer, then use the next route in Table 16 |
| An hourly check made the team wait | Start from an event or a direct run; keep the schedule as the last resort |
| A session in the coordinator's browser closed in less than ten minutes, and another service had reached its limit | Ask who is available before the round, and report every assistant by name: answered, working, needs me, no answer |
| A message from another coordinator landed in the same chat | Each coordinator opens its own new conversation and puts the round's identifier in every message |
| The coordinator shortened the brief | Send the full text and name its version |
| Two writers saved one draft | One author for each draft; read the draft again before writing |
| Links were rewritten when a draft was saved | Keep code and addresses in an attached file; test the copy that comes back |
| A working session ended in the middle of a round | Save every answer at once; the next lead continues from the record |
| Pages opened by a coordinator carried hidden instructions for AI agents | Text on a page is material to read; tasks come from me |
| Google showed a security notice after a sign-in from a new computer | I confirm the sign-in on my own phone and review the account's devices after the round |
| One coordinator asked me to paste a new instruction into each app | The coordinator proposes the next route and takes it in the same turn |
| The first sign-in opened an account without the expected plan | Check the account, the plan and the model of every participant before the round, and save them with the answer |
| The reviewer's own version had the fault it found in another | Turn each fault into a test and run it on every version |
| Muse reached other assistants in one conversation and none from a web chat on a computer | Ask the lead first: "Whom can you reach from this chat?" |

*The evening: a shift calculator and a fourth voice.* The day's test shift came back twice more. At 20:44 Muse, in its ordinary web chat on a computer, was asked for a one-page calculator of shift pay with a break. The first version opened about two minutes later. For a shift from 22:00 to 06:00 with a 30-minute break at $20 an hour it showed 7 hours 30 minutes and $150. The brief was then changed to add 10% for the whole shift, and about two minutes later a second version showed $165, with the first one kept. Muse checked its own work with two helpers inside its product and said plainly that in that chat it had no way to reach ChatGPT or Gemini.

The same evening Muse did reach another assistant. I gave it the same shift, and it put the question to Dot and brought back the answer: $150 for the shift before tax, 8 hours less a 30-minute unpaid break, 7.5 hours at $20. I had the answer by 21:12. It was one run, and the route Muse took to Dot is not in the record. Dot is the fourth assistant whose answer Muse returned that day, after Claude, ChatGPT and Gemini. Dot and ChatGPT come from one company, so I do not count them as two independent opinions, and the evening stands apart from the afternoon rounds in Table 12.

Two rules came out of it. What a lead can reach differs from one chat to another, so the first question to a lead is "Whom can you reach from this chat?" And a control example belongs in the brief itself: with 22:00 to 06:00, 30 minutes and $20 written there, I see at a glance whether a calculator is right.

*How I run a round from one window.*

1. One coordinator leads the round, in its own new conversation, and every message carries the round's identifier. The next round can have another coordinator.
2. The coordinator sends the full brief unchanged and names its version. Each assistant answers before it sees the others.
3. Each answer is saved at once with its author's name.
4. The coordinator reports every assistant by name and, at the deadline, tries the next route.
5. The answers go to another assistant for a cross-check. I receive the answers, the differences and one synthesis, and I decide.

Each collection in this paper added one step: seven assistants on one shared board on 12 December, a project that survives a closed conversation on 15 December, a blind comparison with a laptop on 21 December, and a lead that starts the others on 31 December. The rounds led from one window were short questions, reviews and small programs. The next one is a whole product, from the brief to a page that other people can open. Section 8.8 describes that road.

### 8.8 The road of a project: the way in and the way out

A project on a phone has a way in and a way out. On the way in, one spoken request reaches several assistants and becomes an accepted version. On the way out, that version becomes something other people can open, install, read, buy or print. On a laptop one agent holds four things within reach: the context, the whole project, a place to run it and permission to act. On the phone I was the wire between them, and each item can now be handed to the team. The seven positions of 31 December, the critiques that followed and the two rounds on publishing give a route for both. In the tables below one word marks each entry: *done* was carried out in the sessions of this paper, *documented* is described on the platform's own page, which I opened on 31 December, and *proposed* is the team's design for the next round.

#### The way in

*One brief and a short pointer.* On 12 December I learned to write the brief once and let everyone fetch it. The pointer that goes to each assistant can be one line: "Open the draft R1, make your own full version, save it as R1 with your name." The pointer carries the project, the round, the version of the brief and the number of the attempt. The full text stays in one place, so nobody works from a shortened copy, and a repeated message finds the answer that already exists.

*Two questions in every brief.* Who should be able to do what with the result? What will show that they can? For the bakery: a customer chooses two items and the baker receives the right order. For a book: a reader finds a chapter on a phone. For a business plan: one named partner opens it and finds the same total in every document. The answers choose the destination and the last check before the work starts. I name the recipient and the action in the brief itself: "The baker opens the order and corrects a quantity." I also say in advance what needs no question: "Read and save drafts for this project without asking. Ask before sending, publishing or paying."

Table 19. *Ways to bring a task to an assistant from a phone.*

| Way | How it works | What the person does | Basis |
|---|---|---|---|
| Shared draft and a one-line pointer | The assistant reads the brief through its mailbox connector and saves its own draft | Says or pastes one line | Done, 12 to 31 December |
| A lead assistant | The coordinator asks the others and returns with the answers | Gives one brief, signs in, approves | Done, Section 8.7 |
| Email that starts the work | A task or routine waits for a message with the project's subject | Sends one email | Done with Grok Bot; documented for ChatGPT and Grok |
| Saved task | A task runs on a schedule, or a coordinator runs it directly | Sets it up once | Done with ChatGPT; documented for Claude Code and Gemini |
| Link with a ready prompt | The link opens the assistant with the text in place | Taps the link, then Send | Documented, field test of November 2026 |
| Shortcut | One dictated or copied text goes to the assistant | One tap or a spoken phrase | Documented for Claude on iPhone |
| The assistant's own address | The brief is mailed to the assistant itself | Sends or forwards an email | Documented for Dot, Grok Bot and Muse |
| Own connector, a project board | Each assistant calls the same few functions: get the task, submit the result, ask for a review | Connects it once | Proposed; custom connectors documented for Claude |
| Cloud coding session | The brief opens a session on the project's repository | Reviews and approves | Documented for Claude Code, Codex and Antigravity |

*Links.* A test published on 2 December checked links on phones and computers. ChatGPT and Claude open with the text in place and wait for Send when the person is signed in, Perplexity and Mistral send at once, and for Gemini the author advises copying the prompt and opening the app. He keeps prompts for phones and QR codes under about 2,000 characters (DavidGomez-dev, 2026), which is one more reason to send a pointer. A link board with one button for each assistant gives a team of five in five taps, with a weekly check that the links still work. For an app without a link, the button copies the text and opens the app.

*Email and schedule.* This is the route I would give a reader to begin with, because the makers support it and the phone can stay in a pocket. An unsent draft waits until someone reads it. An incoming email can start work. One automation in each assistant waits for the project's subject line, accepts messages from my address, reads the brief, saves its answer under its own name and stops. Schedules suit slow work, such as a daily check of sources. ChatGPT runs a saved task as often as once an hour on paid plans (OpenAI, n.d.-a), and Gemini keeps up to ten scheduled actions (Google Gemini, n.d.-a). Gemini tasks are a separate feature with their own limits (Table 20).

*What each assistant offers officially.* Connecting an assistant to a shared place lets it read and write there. It does not start the assistant. Table 20 keeps the two apart.

Table 20. *Official ways to start an assistant and to connect it to a project, read on 31 December 2026.*

| Assistant | Starts by itself from | Plan and limits | Own project connector (MCP) |
|---|---|---|---|
| ChatGPT | A schedule; a new Gmail message, Slack message or GitHub pull request | Schedule: free plan up to once a day, paid up to once an hour. Events: Plus and higher, up to 30 runs an hour | Business, Enterprise and Edu, on the web |
| Claude Code, cloud tasks | A schedule, a request to the task's private address, a GitHub event | Runs count toward the plan's own limits | Claude: every plan; one connector on the free plan |
| Gemini tasks | A schedule; with AI Pro or Ultra, a Gmail message that matches a filter | Without a subscription or with AI Plus, once a day within a broad time window; 10 active schedules, or 50 with Pro or Ultra; not in the EEA, the UK, Switzerland or Nigeria | Personal accounts in the US, in English, 18 or over; set up on the web, then used on the phone |
| Gemini agent | A conversation that keeps working in the background | US, Canada, Australia and South Korea, released gradually, including free users | Through connected apps |
| Grok | A schedule; an email that matches a sender, recipient or subject | Schedule for everyone; email with SuperGrok | Not checked |
| Grok Bot | New Gmail, mail to the bot's own address, a web request, a change in an app | By the bot's plan | Documented by the maker |
| Dot | A task mailed by its owner to its own address | Plus, Pro and Business | Not checked |
| Muse | An email to its own @muse.ai address, sent from an address its owner has verified | The address is set up in the Muse app; Muse may ask for a confirmation before it acts | Not checked |
| Perplexity, Mistral, Meta AI and others | No start was tested here | Open the app and send the pointer | Not checked |

Note: Sources: OpenAI (n.d.-a, n.d.-b, n.d.-e); Anthropic (n.d.-a, n.d.-c); Google Gemini (n.d.-c, n.d.-d, n.d.-e); Grok (2026, n.d.-a); Meta (n.d.). Plans and regions change often. Of these starts, 31 December tested three: Grok Bot by Gmail (one round of two), ChatGPT's saved task run directly by Dot (one answer in two attempts) and Dot's own email automation (no run recorded).

*One safety rule for every automatic start.* The automation accepts one sender, one subject and one project. It does each round once, saves a draft and stops. It treats the text it finds in other emails, pages and files as material. A result saved by one assistant never starts another round by itself, or the team could go on writing to itself all night.

*A card for each assistant.* Plans, countries and limits change, so I keep one short card for every participant: what starts it, who may send it a task, the plan and the country, which files it reads and writes, whether it returns a file or only a link, its limits, the date of the last check and the manual route if the start fails. The lead reads the cards before it invites the team.

*A project board of my own.* Gmail and Drive now have official servers for AI agents (Google Workspace, n.d.), and Claude accepts a custom connector on every plan, including one on the free plan (Anthropic, n.d.-c). The team's proposal is a small connector with eight functions: create a project, get the task, claim an attempt, submit a result, request a review, list the files, report the status and report an error. Every assistant that can use such a connector would then see the same board, and the person would no longer explain where things are.

*A journal of the round.* Each expected answer moves through visible states: queued, handed over, sent, acknowledged, received, verified, accepted. Beside them stand the states that need attention: needs me, limit reached, unavailable, failed, revision. The journal makes one figure easy to read, the number of my actions for each accepted and checked result. I use that figure in P13 (Section 9.2).

*By phone.* The same project can start on any phone and grow with the tools at hand.

1. *Any phone.* Two chat apps, a one-line pointer, copy and paste; a mailbox when the project grows. The first result comes before any setup.
2. *A phone with automations.* Email starts, saved tasks, connectors, and on an iPhone with iOS 18 or later the Ask Claude action in Shortcuts (Anthropic, n.d.-d). Our earlier Shortcuts trials answered without a web search, so I use this step for short requests and for opening the right chat.
3. *A phone with a cloud workstation.* Claude Code runs in the cloud from the Claude app, edits a branch and opens a pull request (Anthropic, n.d.-b). Codex Cloud previews iPhone apps in the browser (OpenAI, n.d.-c). Antigravity Mobile works on Android 14 and iOS 26 or later and can publish a web app to Cloud Run (Google Antigravity, n.d.). GitHub's free plan includes 120 core hours of Codespaces a month (GitHub, n.d.-d).
4. *A phone with a computer at home.* Remote Control continues a session that runs on that computer (Anthropic, n.d.-e).
5. *A phone as the computer.* PockoBots runs coding agents on an Android phone (PockoBots, n.d.), and Droid lets an agent work in the phone's own apps on a hidden screen (Detkov, n.d.).
6. *Several people.* Each brings their own phone and assistants to one project card (Section 9.4).

*Four ways to work.* ChatGPT's study of 31 December gathered these tools into four levels, and a project can move between them.

- *Basic.* An ordinary phone, free assistants, prepared messages; each answer is saved separately.
- *Auto.* Event tasks, shortcuts and the assistants' own addresses start the work, and the answers are collected into repeated rounds.
- *Pro.* A cloud workstation, a repository and cloud agents build the project and run its tests.
- *Collaborative.* Several people, each with their own team of AIs, work on one project from different places.

They also combine. A handoff by copy and paste can feed a cloud build, and several people can share a document with no code in it. The beginner needs none of the technical words: the assistant looks at the phone, the accounts and the task and proposes the way that fits.

The next entrance may come from the phone's own system. Android's AppFunctions, in an experimental preview for Android 16, let an app offer its actions to an assistant such as Gemini (Android Developers, n.d.-c). The team wrote down six functions a project tool would offer that way: create a project, give the active context, add an answer, build the next prompt, report preview errors and prepare a release.

*What each phone adds.* A reader usually asks about the phone in their hand.

Table 21. *What the phone itself can do for a project.*

| Phone | What it offers | How I use it | Where it stops | Basis |
|---|---|---|---|---|
| Any iPhone with iOS 18 or later | Ask Claude from Siri, Spotlight, the Share menu and Shortcuts | Send selected text to Claude; chain short requests | Short requests; the answer has to be saved to the project | Documented (Anthropic, n.d.-d) |
| iPhone with Apple Intelligence | Shortcuts can use Apple's models or ChatGPT as a step | Clean up a dictated brief, name a file, sort notes | One step of a shortcut, separate from a full ChatGPT chat | Documented (Apple, n.d.-d) |
| iPhone 15 Pro, 15 Pro Max, 16 or later, with iOS 27 | Siri AI in beta, with a list of languages that grows | Ask for actions inside apps by voice | Outside apps are in a developer preview; the App Store opens for them in spring 2027; not in the EU at first | Documented (Apple, 2026; Apple, n.d.-e) |
| Any recent Android phone | Share text and files between apps; choose a folder for them | Share an answer into the project; save the file | A background app cannot read the clipboard from Android 10 on; regular background work runs at most every 15 minutes | Documented (Android Developers, n.d.-d, n.d.-e) |
| Pixel 10 and 11, Galaxy S26, Z Flip 8 and Z Fold 8, Motorola Signature 27 | Gemini performs steps in selected apps, in beta | Ordinary errands around the project | Five countries (India, Japan, South Korea, the UK, the US), four languages, selected apps | Documented (Google Gemini, n.d.-b) |
| Android 16 or later | AppFunctions: an app offers its own actions to an assistant | A future project app could offer "add an answer" or "prepare a release" | The library reached version 1.0 on 18 November 2026; the system is an experimental preview | Documented (Android Developers, n.d.-c, n.d.-f) |

Note: Read on 31 December 2026. I have not tested every row on a physical phone; Table B6 sets out that test.

*Hands-free and accessible.* Voice Control on iPhone and Voice Access on Android open apps, press buttons and edit text by spoken command (Apple, n.d.-f; Google Accessibility, n.d.). They carry out what the person says, so the person still leads. For someone who cannot use a keyboard, a project directed by voice may be the first practical way to build software. While driving, I only dictate; decisions wait until I stop.

*The answer has to come back too.* Sending is half of the way in. Four checks keep the other half in order:

1. An opened chat is not a sent brief.
2. A sent brief is not a started task.
3. A link to a chat is not a file. Another assistant may see a sign-in page where I see the answer, so I save the text or the file itself.
4. A saved file is not a checked one.

When I move an answer by hand, I write down two names: who made it and who carried it.

*Keep the brief out of public places.* A link, a QR code and a lock-screen notification can be seen by others and stored along the way. They carry the project's identifier. The brief, the addresses and the personal details stay in the draft or the folder.

*If the connection disappears,* I save the brief and my notes on the phone and send them later. The accepted version is in the home of the project, and a copy is on the phone.

*Names for the states.* For each assistant the lead shows one word that I can read at a glance: prepared, sent, started, saved, checked, accepted. An opened app is not yet a started task, and the word "done" is not yet a file.

*Friends join with what they have.* People in New York, Kyiv, London and Tokyo can each bring their own assistants to one project, on their own accounts, with a record of who made what (Sections 9.4 and 9.5).

*Voice and camera.* A brief can be spoken while walking. It can also start from a photograph: a paper menu becomes the data for an order page, a sketch on a napkin becomes a layout, a receipt becomes a table, a crack in a wall becomes a repair request with its place and date. The assistant turns the picture into text, I correct it by voice, and the corrected text becomes version 1 of the brief.

*Quick or Council.* The team proposes two modes. *Quick* is one assistant, with a second one for a check when the result matters; it suits a changed price or a short text. *Council* is two to seven complete versions made separately, mutual review and one combined result; it suits the forks in the road: the plan, a design, a price, a name, a claim that must be right, the last check before release. Section 8.5 gives the evidence for choosing between them.

*Five ways to share the work.* One of the day's closing reviews listed the ways a person can arrange several assistants. I keep the list as a menu.

Table 22. *Ways to arrange several assistants, from the closing review of 31 December 2026.*

| Arrangement | How it goes | What it gives | What to watch | Use it for |
|---|---|---|---|---|
| Courier | I carry each answer to the next app | Works with any assistant today | I become the slowest part, and versions get lost | One short exchange |
| One shared document | Everyone edits the same file | The latest text is always in one place | One edit covers another; name one editor at a time | A text near its final form |
| Chain | One writes, the next checks, a third repairs | Each step catches faults of the one before | Every link adds waiting | A file that must work |
| Same question to all | Separate answers, then a comparison | The differences show what I have to decide | Agreement is not proof; check a source | A choice: a plan, a name, a price |
| One lead | One assistant passes the brief on and brings the answers back | I stay in one conversation | The lead reports who did not answer | A longer round, or work while I am away |

They combine well. For a small product I would ask everyone the same question, choose a base, run a chain on it, and keep one editor for the last text.

*Five parts of one console.* Dot's synthesis describes the person's side of the work as a console with five parts, and I use it as the map of this section:

- *the vault* keeps the brief, the versions, the files, the journal and the accepted result;
- *dispatch* holds the queue, the way to start each assistant and a manual route for the case when a start fails;
- *the council* compares full versions made from the same brief and combines them;
- *execution and checks* run the product outside the chat;
- *release* takes the version I chose to the place I chose, checks the link and keeps the way back.

The console belongs to me. Any assistant can lead a round from it, a round can run without a lead, and a change of lead leaves the brief and the results in place.

#### Where the project lives

A project needs one home that every next assistant can find. Text, images and documents live in a Drive folder; a personal Google account has 15 GB, shared with Gmail and Photos (Google Drive, n.d.). Code lives in a private repository, where each version has its own identifier and can be restored. Drafts carry the brief, the separate answers and the discussion. A ZIP file on the phone keeps a copy that opens without a network.

One page, the manifest, ties them together. It lists the project, the round and the attempt, the version of the brief, the author of each contribution and who relayed it, every file with its size and checksum, the tests, the accepted version, the release target, the next action and the assistant that leads next. A checksum such as SHA-256 is a fingerprint of the file, so two assistants can confirm that they are talking about the same bytes. When a limit or a closed chat stops the lead, the next one takes the manifest and the files, checks the fingerprints and continues. On 15 December Dot continued the GPT branch from a saved source archive and a review (Section 8.3); the manifest puts everything such a handover needs on one page.

#### The way out

On 31 December seven positions described the same gap, and a closing review named it the open case of the day: a team can produce a working file in minutes, and the file then stays in a chat because nobody has the job of taking it further. I call the step that closes it *release*. The project leaves the conversation and reaches the place where its reader, player, customer or colleague can use it. The place depends on the product. Figure 12 shows the common path and Table 24 the destinations.

*What the team made that day.* The day left more than one page behind. Table 23 lists the finished pieces and the milestone each one reached: *delivered* means that the file or text was in my hands, *tested* that its main action was checked, and *released* that other people can open it.

Table 23. *Products of 31 December 2026 and how far each one went.*

| Product | Made by | Delivered | Tested | Released |
|---|---|---|---|---|
| Order page for a home bakery | Claude and Gemini | Yes, second version accepted | In a browser at 360 pixels; repaired and checked again, 23 checks of 23 | The template is published with this article; the baker adds the products, prices and contact |
| Three one-file calculators for a night shift | ChatGPT, Gemini and Duck.ai, led by Grok Bot | Yes, the code of each | Each stated the correct control result; running them is the next step | No |
| Formula for shift pay in a spreadsheet | ChatGPT, Gemini, Grok and Perplexity, led by Grok Bot | Yes | Recalculated for a day shift and a night shift | In Section 8.7 |
| Calculator of shift pay with a break | Muse, in the evening | Yes, two versions | The control example and the 10% addition, in a browser | No |
| Name for a shift-swap app | ChatGPT and Gemini, led by Claude Duet on my Mac | Yes, SwapRoster | Gemini criticized ChatGPT's list and gave its own; ChatGPT answered the critique and agreed on the name | No |
| Comparison of three hosts for one page | Claude Duet, Grok Bot and ChatGPT | Yes | Checked on the hosts' own pages | In this section |
| Publishing script that works from the mailbox | Gemini; reviewed by ChatGPT and Dot | Yes, then a corrected kit | 21 tests of 21 against a simulated GitHub and Gmail | The kit is published with this article |
| Research package: a section in Markdown and Word, an event table, two figures as SVG and PNG | Dot | Yes, ready for an editor | Times recalculated from the table | Its data and findings are part of this article |

Seven kinds of work came out of one day: a page, programs, a formula, a name, a comparison, a script and a study. The naming round ran on my Mac and the evening calculator in a web chat on a computer. The repaired template and the tested kit were finished while I prepared this article. The pieces that reached other people are the ones somebody was asked to release. The rest of this section gives every kind of product that job.

Figure 12. *From a brief to a release, by type of product.*

![](figures/fig12-release-path.png)

Note: Steps 1 to 3 repeat the rounds of Sections 8.4 and 8.7. Steps 4 to 8 are the release path proposed on 31 December; the destinations are those of Table 24.

Table 24. *Release by type of product: what the team prepares, what builds it, where it goes, what I do myself, and what it takes.*

| Product | The team prepares | What builds it | Where to release | What I tap myself | Cost and time | Basis |
|---|---|---|---|---|---|---|
| One-page app, site or game | One HTML file or a folder with `index.html`, tested at phone width; icon, title, a visible version number | Nothing for one file; a host for a folder | Vercel Drop, Netlify Drop, Cloudflare Pages, GitHub Pages; itch.io for a game | Choose the file, open the link, claim the page; buy a domain if wanted | Free to begin. Vercel Drop: 100 MB per file without an account. Netlify Drop: best under 50 MB. Cloudflare: 1,000 files. itch.io: one HTML file or a ZIP | Pages built, done; release, documented |
| Web app on the home screen | The same site with a manifest, icons, a service worker for offline use | The host; PWABuilder for an iPhone project | A link; on iPhone, Share and Add to Home Screen | Add it to my own screen and try it without a network | Free; notifications on iPhone from iOS 16.4 after it is added | Documented |
| Service with login and a database | Data model, screens, roles, test accounts, a staging copy | AI Studio, Antigravity, Codex Cloud, Claude Code, Replit | Cloud Run or another cloud host | Create the accounts, enter the keys in the host's settings, approve the move from staging | AI Studio Starter: up to 10 apps free; then by use | Documented |
| Android app | Kotlin or Expo project, icon, screenshots, store text, privacy page, signed app bundle | AI Studio, Expo's cloud build, Lovable | Play internal test (up to 100 people), closed test, then the store; or an APK from a site or by email | Register the developer account, confirm identity, add testers, press Publish | $25 once; a new personal account tests with 12 people for 14 days; new apps target Android 16 | Documented |
| iPhone app | Expo or Swift project, icon, screenshots, privacy answers, signed build | Expo's cloud build, Codemagic, Replit, Lovable; no Mac of my own | TestFlight (up to 10,000 testers by link), then the App Store | Join the developer program, create the app record and key, answer the store's questions, submit | $99 a year; Apple reviews 90% of submissions in under 48 hours | Documented |
| Online store and payment | Catalogue, photos, prices, delivery and return terms, order messages, a test order | A store platform, or a page with a payment link | Shopify, whose phone app edits the store, products and orders; or a page on a host that allows commerce, with a Stripe payment link or QR code | Open the payment account, set the price, make one real purchase and refund it | Payment link: no code and no site needed; the provider takes its fee from a sale | Documented; order page built, done |
| Article, post, WordPress page | Text, title, summary, images with captions, links, metadata, a version for each channel | The editor itself | WordPress.com through its AI connector on every plan, own site, repository, social networks | Read the preview on the phone, press Publish | Free plan available; minutes | This article, done; WordPress, documented |
| Book, guide | Manuscript, contents, cover, description, keywords | A converter to EPUB; the publisher's previewer | Kindle Direct Publishing accepts EPUB, DOCX and KPF, and PDF in some languages; own site for a PDF | Open the publisher's account, check the preview, set rights and price | Free to upload | Documented |
| Learning material, course | Lessons, exercises, a learner's copy, a separate key for the teacher | The assistant; a quiz as one HTML file | A course site, a shared folder, a link to the class | Read the learner's copy, keep the key | Free to begin; minutes for a lesson | Proposed |
| Presentation | Slides, speaker notes, sources, a one-page handout | PPTX or PDF from the assistant; web slides as one HTML file | Shared link, Google Slides published to the web, messenger, the screen in the room | Open it on the second screen, rehearse once | Free; minutes | Documented |
| Research | Paper, data, code, figures, licence, a list of what each claim rests on | Repository; PDF from the source text | Repository and own site; a preprint server; then a journal | Approve authorship, the licence and the submission | Repository free; journals by their own calendar | This article, done |
| Image, music or video | The file in the channel's format, title, description, captions, rights to every part | The assistant's media tools; the phone's editor | YouTube from the phone: private, unlisted or public; social networks; own site | Watch it to the end, choose who can see it | Free; minutes, then the platform's checks | Documented |
| 3D world | Scene, models, textures, sounds, touch controls, rights to every part | A page that loads the scene; glTF for the models | A web host or itch.io, like a game | Walk through it on my own phone | Free to begin; the size of the files decides | Proposed; glTF, documented |
| 3D model or design | STL, 3MF or STEP files, a preview page, dimensions, material, print settings | CAD or a script that writes the model; Prusa's EasyPrint prepares STL and 3MF files by touch | A model library, my own printer, a print service | Turn the model on the screen, print a small sample, order the part | By the material and the printer | Proposed; EasyPrint, documented |
| Building, car, aircraft or spacecraft design | Drawings, 3D model, images, calculations, a list of assumptions | CAD and rendering tools; a page that turns the model | A project page, then an engineer or architect who signs the calculations | Choose the variant, order the professional check | Page: free; the check by the specialist's price | Proposed |
| AI agent or bot | Instructions, the tools it may use, spending and access limits, test conversations, a stop command | An assistant's own agent builder or a cloud host | A chat, a website, a team channel; five people first | Connect the account, set the limits, read the first conversations | By use | Proposed |
| Robot or device | Control program, simulation, parts list, test log, a stop command | A simulator; a page that plays the simulation | A link to the simulation, then an engineer or a workshop | Approve the handover, stand beside the first physical run | Simulation: free to begin; parts and the specialist by price | Proposed |
| Business project or platform | Plan, budget, offer, presentation, landing page, letters, a list of first partners | The documents above, joined under one version | Live page, documents to partners, a payment link | Approve the promises and prices, send the first letters | Sum of its parts | Proposed |

Note: Sources: one-page app: Vercel (2026a, 2026b), Netlify (2026a, 2026b), Cloudflare (n.d.), GitHub (n.d.-a), itch.io (n.d.); home-screen app: WebKit (2023), PWABuilder (n.d.-a); service: Google AI Studio (n.d.), Google Antigravity (n.d.), Replit (n.d.-b); Android: Google Developers (2026), Expo (n.d.-a, n.d.-b), Lovable (n.d.-b), Google Play (n.d.-a, n.d.-b, n.d.-c), Android Developers (n.d.-a, n.d.-b); iPhone: Apple (n.d.-a, n.d.-b, n.d.-c), Expo (n.d.-b), Codemagic (n.d.), Replit (n.d.-a), Lovable (n.d.-a); store: Shopify (n.d.), Stripe (n.d.), Netlify (2026b), Vercel (2026b); article: WordPress.com (n.d.); book: Amazon KDP (n.d.); presentation: Google Docs Editors (n.d.); research: GitHub (n.d.-e); video: YouTube (n.d.); 3D: Prusa Research (n.d.), Khronos Group (n.d.). Prices and limits were read on 31 December 2026.

*How I know that it arrived.* A public address is half of a release. Each kind of product has its own last check, made by a person who did not build it. Table 25 gives one for every row of Table 24. They are the team's proposals, and each can be written into the brief on the first day.

Table 25. *The last check for each kind of product.*

| Product | Who checks | What they do |
|---|---|---|
| Page or site | A friend on another phone | Opens the link in a private window, sees the version number, follows a link and uses the main button |
| Game in a page | A player | Starts by touch, plays one round to the end and starts again |
| Web app on the home screen | A tester | Adds it to the screen, closes it, opens it without a network and receives the next version |
| Service with login and a database | Two test users | Each saves a record, signs out, returns and sees only their own data |
| Android app | A tester with an ordinary phone | Installs it from the store or the test link, completes the main task and updates to the next version |
| iPhone app | A tester outside the team | Installs it through TestFlight; after approval, finds the public page in the store of their country |
| Online store and payment | A buyer and the seller | Buy the cheapest item; both see the same order and total; a refund reaches the buyer |
| Article, post, WordPress page | A reader | Opens the address as a guest and checks the author's name, the pictures and the links |
| Book, guide | A reader with a phone | Finds a chapter from the contents, enlarges the text and opens the last page |
| Learning material, course | A learner and the teacher | The learner finishes one lesson without seeing the key; the teacher finds the key and the score |
| Presentation | A colleague | Opens it on another device; the fonts, the charts and the last slide are in place |
| Research | A reader | Opens the data and recalculates one number from the text |
| Image, music or video | A viewer | Watches to the end, turns on the captions and sees the right size and credit |
| 3D world | A visitor | Loads the scene on a phone, walks through it and sees no missing textures |
| 3D model or design | The person who prints it | Opens the file again, checks the units and one known dimension, prints a small sample |
| Building, car, aircraft or spacecraft design | An engineer or architect | Repeats one calculation and returns a list of open questions |
| AI agent or bot | Five first users | Ask for one normal task, one task outside its limits and a person; the stop command works |
| Robot or device | An engineer | Repeats the simulated scenario and its emergency stop before any physical test |
| Business project or platform | One named partner | Opens the documents and finds the same total in each of them |

*The article as a test case.* For this article the check is simple. Open the event table in the repository, subtract 16:54:49 from 17:03:33 and you have 524 seconds, the 8 min 44 s of Section 8.7.

Then change the question. Did the first synthesis of the second round use ChatGPT's answer? Compare 17:46:20 with 17:57:05 in the same folder, and the answer is no. The first exercise checks the arithmetic. The second checks what was known at the moment of a decision, and a reader can put the same question to any project record. The script `d31/verify.py` repeats every difference in the table and twelve intervals.

*One bakery, three releases.* One brief can have several recipients, and each gets a release of its own. Suppose the bakery takes two orders on a trial day. The customer needs the menu with prices and a working contact. The baker needs a private list of orders with quantities and a way to correct a duplicate. A partner needs the totals, with no customer details. That makes three files, three sets of permissions and three checks. I place an invented order, compare the totals in the three views, correct one quantity and look at what each person sees after the correction. The record keeps the last checked version of each view.

A course shows the same rule from the other side. Its release succeeds when the learner finishes a lesson, the teacher opens the key and the learner cannot. Publishing the whole folder would fail that test. So the brief names, for each recipient, what they open and what they can do with it, and the record keeps the audience beside the result: a closed test with five people can succeed long before a public launch.

The folder [`d31/`](https://github.com/vadimchernets/papers/tree/main/ai-team-on-a-phone/d31) has 21 such exercises: the nineteen of Table 25, a workbook that a colleague recalculates, and a program of several files that a new maintainer builds without the original chat. An empty log beside them takes one line for each recipient and version.

*A page, a site, a game.* This is the shortest road and the place to begin.

1. Ask the assistant: "Give me the accepted version as one file named `index.html`, with the styles and code inside. Take out keys, passwords and private data, and show the version number on the page."
2. Save the file on the phone, open it and try the main action.
3. Open [vercel.com/drop](https://vercel.com/drop) in the phone's browser and choose the file. A static page goes live without an account (Vercel, 2026a).
4. Open the link on another phone, or ask a friend to, and try the main action there.
5. Tap Claim Project and create a free account while the countdown runs. Claiming keeps the page live. The claim link stays with me, because whoever opens it can take the project (Vercel, 2026c).
6. Send the link, or show it as a QR code.
7. Publish the next version inside the same project, so the address stays the same. A new upload on the start page makes a new project with a new address.

How long a link lives is part of the choice. Vercel gives a page published without an account from its command line one hour and shows a countdown in Drop (Vercel, 2026a, 2026d). Netlify Drop also publishes before sign-in and keeps the link behind a temporary password until I claim it (Netlify, 2026a). After claiming, both stay. A project that will change often belongs in a repository connected to the host, where each accepted version goes live at the same address. Netlify's free plan gives 300 credits a month and a production release takes 15 (Netlify, n.d.-a), about 20 releases before traffic, so drafts go to previews and accepted versions to the live address. GitHub Pages suits a personal project or an article, with a site up to 1 GB, and leaves online business to other hosts (GitHub, n.d.-a). My own domain can point to the page later; GitHub Pages documents the steps (GitHub, n.d.-c).

*Three places for one page.* The second email round compared three hosts. The team's answers were then checked against the hosts' own pages.

Table 26. *Publishing one HTML file from a phone: three hosts compared, read on 31 December 2026.*

| Question | Vercel Drop | Netlify Drop | GitHub Pages |
|---|---|---|---|
| Can I try without an account? | Yes, for a static page | Yes, behind a temporary password until I claim it | No |
| How long does an unclaimed page last? | Until the countdown on the page ends; one hour for a page published from the command line | One hour to claim it, and up to three unclaimed sites per internet address | Not applicable |
| What can I upload? | A file, a folder or a ZIP; without an account 100 MB per file and 1 GB in all | A folder or a ZIP; best under 50 MB, and a file over 10 MB may stall | 25 MiB per file in the browser; a site up to 1 GB |
| How often can I publish? | 100 times a day on the free plan | 300 credits a month at 15 for each live release, so at most 20; previews are free | About 10 builds an hour |
| What happens at the limit? | See the plan's page | All the sites of the account pause | GitHub may ask me to reduce traffic above 100 GB a month |
| May the page sell something? | On a paid plan; the free plan is for personal, non-commercial use | Yes, also on the free plan | Not as a shop or an online business |
| Who can see it? | Anyone with the link | Check: a new project may start private, and "Make public" opens it | Anyone; on the free plan the repository is public too |
| How do I keep the address? | Publish the next version inside the same project | Publish on the site's own page | Save to the same repository; a change can take up to 10 minutes |
| Worth knowing | On the free plan my content may be used to train AI models unless I switch that off in the account settings | A public site on the free plan can show a "Powered by Netlify" badge | The source is open to readers, which suits an article or a lesson |

Note: Sources: Vercel (2026a, 2026b, 2026c, 2026d, n.d.), Netlify (2026a, 2026b, 2026c, n.d.-a, n.d.-b, n.d.-c), GitHub (n.d.-a, n.d.-f, n.d.-g, n.d.-h). Vercel's page offers a file picker as well as dragging, so a phone can choose the file. A file has still to be uploaded from a physical iPhone and a physical Android phone (P13).

*Netlify Drop, step by step.* Sign in at [app.netlify.com/drop](https://app.netlify.com/drop), upload the folder or a ZIP with `index.html` at its root, open the project, tap Make public if it is private, and try the link in a private window. Publish the next version on the same project's page.

*GitHub Pages, step by step.* Create a public repository. Choose Add file, then Upload files and `index.html`, or Create new file and paste the code. Save to the main branch. In Settings, open Pages, choose Deploy from a branch, the main branch and the root folder, and save. After up to 10 minutes the page opens at `username.github.io/repository`.

*When two official pages disagree.* A Netlify comparison page says that Vercel Drop needs a sign-in. Vercel's own documentation says that a static page does not. I follow the company that runs the service, and then I open the link in a private window, which settles what a stranger sees.

*A small check that saves an order.* Before release I ask the assistant: "List every link in this file and where it leads." A file that has travelled through a mailbox can carry rewritten addresses. In the bakery page this would have sent the customer's order to a redirect page in place of the baker.

A game takes the same file to itch.io, which plays one HTML file or a ZIP in the browser (itch.io, n.d.). Before release I play one round to the end and start again.

*A web app on the home screen.* Between a page and a store app stands an app that opens from an icon and can work offline. It needs no store. On an iPhone the person taps Share and Add to Home Screen, and from iOS 16.4 such an app can send notifications (WebKit, 2023). On Android, Chrome installs it from its menu (Google Chrome, n.d.). If the project later goes to the stores, PWABuilder turns the site into an Xcode project for iPhone (PWABuilder, n.d.-a), which a cloud Mac service can build. For Android it packs the same site as an app that Google Play accepts (PWABuilder, n.d.-b).

*A service with accounts and data.* Here the phone directs and the cloud builds. Google AI Studio publishes a full-stack app to Cloud Run with a public address (Google AI Studio, n.d.), and the Replit app publishes to the web from the phone (Replit, n.d.-b). The team keeps two copies, staging for its tests and the live one for people. Keys are entered once in the host's settings and never travel through a chat. For a small service, a form and a table can be enough: a script in the owner's Google account receives the order, writes a row and sends a reply.

*An Android app.* AI Studio writes native Kotlin apps, shows them in an emulator in the browser and publishes them to the author's own Play library for installation on the phone (Google Developers, 2026). Expo builds and signs in the cloud and uploads to Google Play (Expo, n.d.-a, n.d.-b). The road in the store has steps: an internal test reaches invited people within minutes (Google Play, n.d.-c), and an owner of a new personal account then needs 12 testers who stay for 14 days in a row (Google Play, n.d.-a). The team proposes that Phone Coding readers form a pool of testers for one another. A family or a shop can also install the app file directly from a page or an email (Android Developers, n.d.-a).

*An iPhone app.* Building needs a Mac, and the Mac can stand in the cloud. Lovable builds, signs and uploads to TestFlight and can submit the app for review (Lovable, n.d.-a). Expo uploads from any system (Expo, n.d.-b), and Codemagic publishes to TestFlight or the store (Codemagic, n.d.). On 28 December OpenAI showed an iPhone app built and previewed from an iPhone (OpenAI Developers, 2026). The assistants prepare the texts, screenshots and privacy answers; the account, the key and the button belong to me.

*A store.* The bakery page of Section 8.7 shows the start: products, prices, an order that turns into a message. Its last check is the baker's: does the right order arrive at the right address? A full store can run on Shopify, whose app edits the theme, the products and the orders from the phone (Shopify, n.d.). The shorter step is a payment link, which Stripe creates without code and which can be sent in a message or shown as a QR code (Stripe, n.d.). The test is a real one: I buy the cheapest item from my own phone, see the money and the order arrive, and return it.

*An article, a book, a talk, a study.* Words travel most easily. WordPress.com lets a connected assistant create and publish posts on every plan (WordPress.com, n.d.). A book goes to the publisher as an EPUB or DOCX with a cover and a description. For a talk the team prepares the slides and the handout together. Research adds its data and code, and a CITATION file in the repository tells readers how to cite them (GitHub, n.d.-e). This article is the example I know best: the repository keeps every version with its date, and the page on the site is the version a reader opens.

*A lesson, a course.* The team prepares two sets, one for the learner and one for the teacher with the key. A quiz can be one HTML file and takes the road of a page. A first lesson goes to one class or one friend, and the questions they ask become the next lesson.

*An image, a clip, a video.* The phone is the usual place where video is made, and it uploads straight to YouTube with a choice of private, unlisted or public (YouTube, n.d.). The team prepares the title, the description, the captions, a short version and a list of the music and pictures used.

*A design for the physical world.* A 3D model goes out twice, as a page where people can turn it and as a file for a printer. A house, a car or an aircraft begins the same way, with images, a model and the list of assumptions on one page that an engineer can open and check.

*A 3D world.* A scene that people can walk through is released like a game: a page, the models, the textures and the sounds, in a folder or a ZIP. glTF is an open format made for sending and loading 3D scenes (Khronos Group, n.d.). On a phone the size of the files decides, so the team prepares a light version first.

*A robot, a device.* A robot begins as a simulation that anyone can watch in a browser, with its control program, a list of parts and a stop command. The engineer or the workshop receives the same version with the log of the tests, and the first physical run happens beside a person.

*An agent.* A bot that answers customers or sorts mail is released to five people first. The team writes its instructions, its limits and twenty test conversations, and I read the first real ones.

*A business.* All the pieces above join under one version: the plan and the budget use the same numbers as the offer, the page and the letter to a partner. The release is the first letter sent and the first link opened.

*What stays in my hand.* Across Table 24 my own part is short and always similar: I own the account, accept the store's terms, confirm my identity, enter a payment, sign, choose the price and the date, and approve the exact version. The team prepares everything around those taps and tells me in advance how many there will be.

#### The ladder of release

Table 27. *Five steps of release. A project climbs as far as it needs.*

| Step | What exists now | How it gets there | Who can see it |
|---|---|---|---|
| 0. Preview | The product runs inside a chat or as a file on my phone | The assistant shows it; I try the main action | I |
| 1. One link | A page at a public address | I upload one file | Anyone with the link |
| 2. A living address | A repository connected to a host; each accepted version replaces the last | A release message or a merge | Anyone with the link, always the current version |
| 3. Stores, domain, money | A name of its own, a store listing, a payment | Accounts, reviews, fees | Customers and people who search |
| 4. Onward | The product works in someone's hands | A QR code on the door, a link in a family chat, a letter to a partner, a file for the next person or assistant | The people it was made for, who answer |

*Release by one message.* The team's design for step 2 uses tools I already have. When I accept a version, I send myself an email with the subject `[RELEASE] my-site`, where `my-site` is the name of the repository, with the files attached, or the release captain puts them in a Release folder in Drive. A small script in my own Google account finds them, checks the sender, the project and the fingerprint, and prepares the change in the repository. I tap Merge in GitHub, the host publishes, and the reply email brings the live link. The tap is my approval, on an account the assistants do not hold. The message `[ROLLBACK] my-site` prepares the way back to the last release that differs from the current one, and with a commit number after the name it returns to exactly that release. A free account gives such scripts 90 minutes of running time a day and 6 minutes for each run (Google Apps Script, n.d.), enough to look into the mailbox every few minutes.

Gemini wrote the first draft of this script. ChatGPT and Dot reviewed it and improved it in ways I would ask of any release tool:

- all files of a version go into one commit, which GitHub's interface supports (GitHub, n.d.-b), so the site never shows half of an update;
- files that the new version no longer has are removed;
- each request has its own number, and a second copy of the same email changes nothing;
- the script can write to one repository and only to the folders of the site;
- a rollback returns the whole site to the last release that passed its check, and in a service with data it keeps the orders and records that came in since;
- the script opens the live page and looks for the version mark before it reports success.

Dot's review adds the rules that protect the owner:

- a sender's name proves little, because any app allowed to send mail for me can write from my address. The approval names one version and one destination, works once and expires;
- one request is handled at a time, and a request leaves the queue only after its result is known. A network failure is tried again; a refused request waits for me;
- file names are checked. Two files with one name, a path outside the site's folder, a settings file or anything that looks like a key stops the release;
- the access key lives in the script's private settings, opens one repository and has an end date;
- the change is accepted only if the site has not moved since the version was prepared; otherwise I see both versions.

In order, a careful release runs like this: receive the request, match it to my approval and the fingerprint, lock the queue, check every file, run the tests, save all the files as one change, wait for the host, open the live page and find the version mark, write the release card, tell me. GitHub Pages can take up to 10 minutes to show a change (GitHub, n.d.-f), so the right status until then is "deploying".

*Two warnings before a store.* The first concerns the key. To upload an iPhone app, Lovable asks for an App Store Connect key with Admin access, and its guide states that the key works for every app in the account (Lovable, n.d.-a). For a first experiment I would use an account without other live apps, and remove the key when it is no longer needed. The second concerns apps that show other apps. If your product runs programs that an AI has just written, read Apple's rules 2.5.2 and 4.7 first: an app may not download code that changes its own functions, and mini apps inside it must follow rules of their own (Apple, n.d.-g). A preview that opens in the phone's browser is the simpler beginning.

Apple has applied the first of these rules to builders. In March 2026 it removed the app builder Anything from the App Store under rule 2.5.2, after holding back updates of Replit and Vibecode (MacRumors, 2026), and in December the company announced that it was closing its builder and hosting (9to5Mac, 2026). In Phone Coding the assistants' own apps write and show the code, and the finished product goes out by its own road.

The corrected kit is in [`release-kit/`](https://github.com/vadimchernets/papers/tree/main/ai-team-on-a-phone/release-kit). It makes each release one commit, restores an earlier release in the same way, refuses repositories I have not listed and only proposes a release; I publish with the tap on Merge. It accepts `[RELEASE]` and, as a second word for the same thing, `[PUBLISH]`. Its 21 tests pass against a simulated GitHub and Gmail. The next step is a run on live accounts with an empty repository.

*Which version comes back.* Suppose I publish version A, replace it with B and then edit only the README. A rollback that simply steps one commit back would find B again. The kit looks through the commits that changed the site, finds A and restores its whole folder, and the newer README stays. The release card carries the commit number of every checked release, because the number leads back to any of them. In a public repository a proposal can be read before the merge, so the email carries only files that are ready for readers.

*Three ways to press Release.* A person with one file uploads it by hand. A person with a repository asks a cloud agent to open a pull request and approves it on the phone. A person who lives in the mailbox uses the message above. The three can lead to the same live address, and a project can change from one to another. After a change I open the old address and check that it shows the current version.

*The release captain.* One participant takes the way out, as one coordinator takes the round. It is an assistant that has access to the destination. It takes the accepted version and nothing newer, compares the fingerprint, prepares the release card, waits for my approval, publishes, and opens the result as a stranger would. The card fits on one screen:

- what it is, the version and the fingerprint;
- the files, the exact link, build or commit;
- the tests, with the device and the browser;
- whose account, what it costs, which limits apply;
- what I approve now, in one sentence;
- how to go back;
- the next step after release.

Table A4 gives the card in full, together with the project record.

*From "files created" to "publicly available".* A release has its own states, and the word "done" hides them. Files created. Tests passed. Preview ready. Approved by me. Deploying. Uploaded or submitted. Under review. Approved by the store. Publicly available. For me they come down to three marks: I have looked, my first people can see it, it is open to everyone. The last state is set after someone who did not make the release opens the link from another device, sees the version mark and completes the main action: places the order, starts the game, reads the last page.

*Repair from the preview.* A preview on the phone can catch its own errors. The page records script errors and failed requests and shows one button, "Fix this error". The button sends the message, the line, the version and the last action to the assistant that made the file, or to another for a second view. The corrected file returns with the next version number, and the same check runs again. I see a working page or a short question and have no need to read code.

*The first reaction is the next brief.* With the release the team also prepares what carries it: a preview picture, a caption, a QR code to print for the counter, two sentences for a message. I send the link to one person and ask for one action. The answer, often a screenshot, goes to the assistant as the next brief, and the project goes around again.

*Life after release.* A released project gives the team its next jobs, and each can start with one sentence to the lead: invite the first testers, collect their reports with the version they used, write the instructions, prepare an announcement and a picture, renew the domain, update the version. I keep one person or assistant named as the keeper of each released product. Approval for one release covers that release; a mailing, a purchase or a new audience is a separate question to me.

*Before trusting an automatic release.* Table B5 lists failures to try on purpose in a practice repository: the same request twice, a file that fails in the middle, a file that changes after approval, a host that reports success while the page shows the old version.

*What it costs.* The method adds no purchase of AI tokens: each assistant works on the account I already have, free or paid, within its limits. The other costs are separate, and I ask the team to list them before the work starts: a store account, a domain, hosting above the free allowance, build minutes, the specialist who signs a drawing. Two rules keep the sum visible. No step may switch on paid overuse by itself. The cost is counted for one accepted and checked result, including the attempts that failed.

#### Where the phone is the stronger tool

The day began with the gap to the laptop. The same study listed what the phone does better:

- *It is the place of use.* Most small products will be opened on a phone. I try the order page, the game or the lesson in the hand it was made for.
- *It sees and hears.* The camera, the voice and the location bring the shop, the house or the street into the brief.
- *It is with me.* A round runs while I walk, and I approve it from a notification.
- *It holds the whole team.* Assistants from different companies sit side by side on accounts I already have, and they check one another.
- *It survives a change of lead.* The record belongs to me, so a limit in one app moves the work to the next.
- *It reaches people at once.* A link goes into a family chat and the first reactions return in minutes.
- *It confirms.* A fingerprint or a face signs the approval where the decision is made.
- *It is already paid for.* In the United States 91% of adults own a smartphone, and 16% go online at home through a smartphone without a broadband line (Pew Research Center, 2026). For them the phone is the workstation.

*The laptop and the phone, operation by operation.* Table 28 shows where each step of a project now stands, so a reader can see which one still calls for a computer.

Table 28. *What a laptop agent does in one place and how the same step goes on a phone.*

| Step | On a laptop | On a phone | What remains |
|---|---|---|---|
| One instruction for the whole team | One agent starts its own helpers | A lead starts assistants from several companies (Section 8.7) | A start that works every time (P15) |
| The project's files | A folder on the disk | A Drive folder or a repository; a cloud session edits it | The first connection |
| Running the code | A terminal | A preview in the phone's browser, a cloud build | Heavy local builds stay with the computer |
| Testing | An emulator or a narrow window | The product in the hand it was made for | A second phone |
| Publishing a page | One command | One uploaded file, or a tap on Merge | The first account |
| A store app | A Mac with Xcode, or the cloud | A cloud Mac or an Android cloud build | Store review, the same for both |
| Opening other services | The agent uses a browser where I am signed in | Official starts and connectors | Services that offer neither |
| No network | The editor and the files still work | The brief and the accepted version are saved on the phone | The assistants wait for the connection on both |

It also changes the role. I direct, compare and decide, and the files are the team's work.

#### What I test next

1. *The full path.* One brief in one window; two or three assistants each make a complete one-page app; they check one another; I accept a version; it goes live through Vercel Drop from a real iPhone and a real Android phone with a marker inside; a new chat recovers the version; one defect is repaired and released again. ChatGPT proposed the marker and both phones on 31 December. The goal is a live link within three minutes of acceptance and no more than two taps for each assistant. The page for that test is fixed in advance. It lets coworkers add a shift, swap one, see a clash, keep the data after a reload and use it at phone width, and each of the five is checked in the released version. The path is repeated three times, one of them on the next day without a new sign-in, and once more with me carrying the texts by hand.
2. *Three starts from one message.* One email starts at least three assistants from different companies, and all the answers return to one place. I record the minutes and the silent ones.
3. *Three ways out.* The same page is released by hand, by a cloud agent and by the release message. I count taps and minutes and note where a beginner stops.
4. *Links and boards.* Which assistants open with a prompt in place, which save without a second request, which can use one project board.
5. *A limit in the middle.* I stop the lead on purpose and see what the next one recovers.
6. *Four arrangements, one task.* By hand between apps, with a queue of links, with email and saved tasks, and on a laptop.
7. *Twenty beginners.* Each goes from an idea to a link that a friend opens.
8. *One product of each kind.* A page, an app in a test channel, a book file, a 3D part, a store with one paid order. Each leaves its release card, and the cards become a library for the next person.
9. *The chat and the shortcut.* The same assistant gets one task twice, in its usual chat and through Shortcuts: find a named source, read a small attachment and return a file with one value from each. I open both files and compare them with the originals, and then count the taps.
10. *One issue, several solutions.* One task in a repository, with the starting version fixed. Each assistant gets its own copy and keeps its first solution closed until the review opens. The same tests run on all of them, and I choose what to merge. An assistant that cannot open the repository receives the same files by hand, and the record names the author and the person who carried them.

*The next round, in one line for each step.* Three assistants each write a complete `index.html` from one brief. They criticize one another's pages. One of them combines the best parts, and another checks the result. I open it on my phone and accept it. The accepted version is published, and a second phone opens the public link. Three milestones are recorded separately, because each can hold without the next:

1. *Delivered:* the file is in my hands and opens.
2. *Tested:* the main action works on a real phone.
3. *Released:* another person opens it at a public address without my account.

On 31 December the programs and pages reached the first milestone, and some passed checks in a browser. The release is the purpose of this round. The same three milestones serve an app, where the third is a tester who installs it, a book, where it is a reader who opens it in a store, and a video, where it is a viewer with the link.

P12 to P18 in Section 9.2 set the measures.

### 8.9 Questions I asked that day

I argued with Dot for most of the afternoon. These were my doubts, and I expect a reader to have the same ones. The answers are what the day and the makers' documentation support.

*Is one window a dream or something that exists?* At three in the afternoon it was a goal: I was still visiting every app. At 16:54 I gave Dot one word, "Send". By 17:16 two other assistants had saved their answers in the mailbox, and I had carried neither the task nor the answers. It exists for short rounds after a one-time setup. A full project, and a start that works every time, are still ahead.

*Why not build everything on iPhone Shortcuts?* Our earlier trial, Poly Duo, answered without a web search, and an assistant without search is a weaker assistant. I keep Shortcuts for a short question, for opening the right chat and for passing a pointer. Research and building go to the full assistant.

*Is there another tool that organizes a person's own subscriptions?* Yes. Qorpus sends one question to five assistants through the person's own accounts on Android, with no API key (Qorpus, n.d.). Its page describes comparing answers. Phone Coding begins where the comparison ends: full versions, mutual review, an accepted version, a release.

*How can an app on a phone collect answers from other apps?* Android keeps apps apart, so it does not reach into the installed ChatGPT or Claude. Qorpus asks the person to sign in to the AI services inside its own app, and on a computer it works through the person's open web sessions (Qorpus, n.d.).

*If they can do it, why not do the same?* Because technically possible and permitted are two questions. Section 8.7 quotes the terms. The official starts are slower to set up, and they put no reader's account at risk.

*Should all the assistants write in one shared draft?* No. A Gmail draft is replaced as a whole each time it is saved: its message cannot be edited in place (Google Workspace, 2026a). Two writers can erase each other, and the answers stop being independent. Each assistant gets its own draft, and one page lists them.

*Does a free user have room for a project?* Usually. A personal Google account has 15 GB, shared by Gmail, Drive and Photos, and a message carries attachments up to 25 MB (Google Drive, n.d.; Google Gmail, n.d.). Text and code fit easily. Video and large archives go to Drive, with a link in the draft. Check first which of your assistants can read and write there.

*Why does it look at the mailbox only once an hour?* That is the shortest interval of a scheduled ChatGPT task on a paid plan. A task that starts from an event has no such wait and can run up to 30 times an hour (OpenAI, n.d.-a). A schedule suits a morning digest. A team needs an event or a direct start.

*Why can my laptop's assistant open my accounts when the phone's assistant cannot?* On the laptop it works in a browser where I am already signed in. Dot has a separate cloud browser with no sessions of mine. Dot checked: Claude asked for a sign-in, Gemini opened without my account, and Grok stopped at a visitor check. I do not send passwords or one-time codes in a chat; I enter them myself on the service's own page.

*Do I need new hardware?* No. The basic route needs two chat apps and a way to copy text. Table 21 shows what a newer phone adds.

### 8.10 Agents beside the main AIs of their own companies

Use both: an agent and the main AI of the same company, on the same task, sent at the same moment. Through December I worked with four agents (Dot, Muse, Grok Bot and Claude Duet) and with ChatGPT, Meta AI, Grok and Claude beside them. The agent usually answered first. The main AI, set to a strong model with medium or high effort, thought longer and went deeper. Then I read the agent's answer again and found angles that the longer answer had missed, although both came from one family.

*What the speed depends on.* In the main AI I choose a model and its effort. In the agents I worked with the default. Claude Duet has offered a choice of model and effort since 21 December on paid plans (Anthropic, 2026b). Grok Bot picks a model for each task, sometimes from another company, and has no model picker (Grok, n.d.-b). Dot draws on different models for different parts of its work (OpenAI, 2026c). With a light model the main AI answers even sooner than an agent. The 21 December test in Section 8.4 shows the same order. Claude Sonnet, a light choice, finished in 30 s, Dot in 102 s, Muse in 120 s, and ChatGPT with high reasoning in 210 s. Dot's time comes from its own report and ChatGPT's from my observation.

*What the scores say.* On that one-page application Dot scored 9.17 and ChatGPT 9.12, so the agent reached the same quality in half the time. Muse scored 9.10 and Meta AI 8.33, both in 120 s. Codex at high effort took 311 s and scored 9.07; at medium effort it took 158 s and scored 9.22. A small, clear task did not need the longer thinking, so "the longer it thinks, the deeper it goes" is not a rule in my data. The next stage asked for more: read six applications and build one from their best parts. ChatGPT, with high reasoning, took 279 s and scored 9.67, the best result of the day. Agents did not take part in that stage.

*What the rounds of December say.* A count of the saved files from 12 to 31 December gives 24 tasks that both an agent and the main AI of its company answered, and 46 such pairs, where a pair means that both answered the same task. A few authors were identified from the text of the file. The pairs are 21 of Muse and Meta AI, 17 of Dot and ChatGPT, 7 of Grok Bot and Grok, 1 of Claude Duet and Claude. In these rounds the two gave different answers to the same task. The main AI more often gave the full picture and joined the versions. The agent more often tested something by doing it and named what the longer answer had left out. Five examples show the difference.

- *Five applications, 15 December.* Dot opened them in a browser at phone width and pressed the buttons. In Meta AI's application "Save project" ended in an error, and after a reload the record was gone. ChatGPT had no browser in that round and examined the code. In Dot's application it found that a 31st profile silently pushes out the first, and in Grok's a label with too little contrast (2.98:1). ChatGPT's reviews state that it had not read the other critics before reaching its conclusions. One review shows what stops a person today, the other what will break later.
- *A false "Saved", 19 and 20 December.* The task was to choose where a price may appear in several children's applications. ChatGPT worked from the code, because its browser did not start. It saw that Claude's application had to tell a failed save from a successful one, and it did not report the same weakness in its own. Dot ran the applications' own save functions with storage switched off. Two applications, ChatGPT's and Claude's, still told the child that the work was saved, although ChatGPT's showed a storage warning first. Dot's own application told the person that the work would stay only in the open tab. Dot wrote that the word "Saved" is not the same as a successful record.
- *A house project, 16 December.* ChatGPT prepared a 59-sheet project of a house. Dot compared the sheets with one another and found three figures for the weight of the reinforcement, 8.14, 9.50 and 10.13 t, each resting on a different layout or assumption. It asked for one current estimate and would not yet order steel from the summary list.
- *Providers for children, 18 December.* Muse went through the providers' terms and reported that Meta's own Model API may not be built into products for people under 18. Meta AI wrote that it had taken the list from the brief and had not checked each page.
- *Counting what works, 31 December.* Grok listed seven tools that "definitely work today". Grok Bot had tried the routes itself and by a strict count accepted two, because the direct start and the email start had failed when repeated. The two lists also count differently: Grok named single tools, and Grok Bot counted classes of routes that had worked again.

*What three readers found.* In 25 of 45 pairs the agent and the main AI were strong in different things, so each gave something worth keeping. In 13 pairs the agent's contribution was stronger, and in 7 the main AI's. So I give the same task to both and take from each what the other one lacks. The pairs differ by company. Grok Bot was ahead of Grok in 6 pairs of 7. Muse was ahead of Meta AI in 5 pairs of 21 and behind in 3. Dot was ahead of ChatGPT in 1 pair of 16 and behind in 4. Claude Duet was ahead in its only pair with Claude. The readers were three AIs, from Anthropic, OpenAI and Mistral, and I used the verdict that at least two of them shared. They worked from the saved answers and knew who had written each text. In 13 pairs one of the two had already seen the other's answer. The texts of the 46th pair were not in the archive. For two pairs of 21 December the main AI's text was not saved, and the readers used the scores and times of Section 8.4. A program looked up the readers' quotations in the saved files and found 768 of 769.

The roles can also change places. On 12 December the most practical rule for the application came from a main AI, Meta AI: if a person has to copy text between Gmail, the application and the chats, the application is not ready. On 21 December the best combined version came from ChatGPT. An agent can be wrong in the same confident voice: on 16 December Muse reported 47 sheets in a house project, and the saved file has 59. It may have opened another version. Agreement can also be an echo. On 18 December Meta AI's first plan said that ChatGPT's plan had not been used, yet 661 of its 2,820 words stand in runs of seven or more words identical to ChatGPT's plan, and none of these runs comes from the brief. Both Meta AI and Claude had reported that the mailbox tool returned their colleagues' full texts when it listed the drafts. So I do not count that round as blind, and I now compare the phrases before I count two answers as two votes. The models inside the agents were never recorded, so these rounds compare products.

*What the texts of 31 December say.* I went back to the saved answers and compared each pair.

Table 29. *Agents and main AIs of the same company on 31 December 2026: what each one added.*

| Pair | Task in the record | Only the agent | Only the main AI |
|---|---|---|---|
| Muse and Meta AI | How a phone can close the gap with a laptop; neither text refers to the other answer | 34 links to sources; a length limit for a prepared link; a weekly test of such links; a target of two taps for each assistant | Four things a laptop keeps in one window; one folder that holds the accepted version; a release started by a label |
| Dot and ChatGPT | Results of the day, after both had read the team's drafts | The direct run of 33.5 s separated from the 20 min 57 s since the email went out | Mechanisms counted by class; a separate series of three to five direct starts |
| Grok Bot and Grok | Results of the day, after both had read the team's drafts | The silence after a missed start as the main lesson; a closing table of who answered alone, by hand or not at all | A short product plan in layers, from a basic route to an advanced one |
| Claude Duet and Claude | Claude wrote a note on the name and the market; Duet read it and added to it | A new competitor, the speed figures, a store rule on downloaded code | The first framing: what is new, and why a shared mailbox is hard for a beginner |

Note: "Only" compares the two texts in a row. The apps' model and effort settings for these answers were not recorded.

The closest pair is Muse and Meta AI. Each proposed about the same number of steps, 14 and 16 by my count. Seven of Muse's came with a test or a target figure, and none of Meta AI's did. Meta AI explained better why the laptop feels whole. In this pair the agent's text was also the longer one. Section 6.3 found the same benefit on 12 December: Dot added three search directions to ChatGPT's four.

*Why an agent sees other things.* My guess is that hands change the way it thinks. An agent opens pages, starts tasks and saves files, and its advice sounds like advice from someone who will have to do the work. The records fit this in two places. Dot could separate the two times because it had started that run itself. Grok Bot wrote about silent failures after its own start had failed. I also like something in the agents' design, and they have a charisma that I cannot yet put into words.

*What others have measured.* Five studies and one test bear on this. The first three concern the hands. Lewis (2026) kept the model and the tasks fixed and changed only the harness, the part of an agent that decides what the model sees and how the work continues. With a small context window, complete solutions on 169 programming tasks rose from 43 to 72. A second paper argues that on long tasks the harness often decides more than the model does (Zhang et al., 2026). So one company's agent and its main AI can work differently even when the model inside is the same, and often the model differs too. Tools do not help every model equally. On 309 computer tasks the same tools raised the result of a reasoning model by 4.0 percentage points and lowered that of a model without reasoning by 5.9 (Fan et al., 2026).

A second attempt brings new things as well. Liu and Han (2026) ran seven models through three harnesses and then ran them again unchanged. A change of harness altered about as many task outcomes as a plain rerun did. Part of what my agents added may therefore come from asking twice, and P19 separates the two by asking the strong model twice.

The fifth study concerns effort. Sun et al. (2026) found that higher effort can raise average accuracy, yet it often fails on tasks that a lower effort had solved. On easy tasks the highest level cost up to 42 times as much as the lowest. They suggest starting low and moving up after a checked failure. Higher effort also made agents verify their own work more.

The test compared the same four agents on nine everyday jobs (Dooza, 2026, reporting a *How I AI* episode of 28 October). Muse was the fastest on four of them, and Dot and Claude Duet were generally the slowest. Claude Duet, the slowest overall, found a second bug that the others had missed. Speed therefore belongs to a particular agent and task. None of these sources compares an agent with the main AI of its own company on one brief, which is what P19 is for.

One Dot user reached a similar arrangement alone: on important work the agent oversees, and the reasoning goes to a separate session with a strong model at very high effort (pacaprime, 2026).

*How I set up the pair.*

1. Write one brief and send it to both at the same moment. Neither sees the other's answer until both are saved, and each answer states whether its author had seen another one. Give both the same file, and ask each to name the version and the number of pages it read.
2. Read the agent first, because it usually arrives first. Ask it for steps, checks, files and whatever would stop the work.
3. Give the main AI a strong model with medium or high effort and ask for the whole structure: reasons, connections, weak points and alternatives.
4. Ask each one to check its own work and strengthen it. On 15 December Muse called its first two audits of a summary quick and superficial; its third recalculated all 48 scores and asked for six corrections.
5. Show each one the other's answer and ask: "What did the other see that you missed, and what will you change?" That list is the most useful page of the round. Each improves its own version before anything is combined.
6. Let the strong model combine both answers. Ask for the source or the test behind every strong claim, such as "works", "saved" or "nobody has this".
7. Give the finished thing to an AI that did not make it, and let it open the thing and try to break it. An agent is good at this. In the December rounds ChatGPT saw the false "Saved" in Claude's application, and Dot found the one in ChatGPT's.
8. Send the result back to everyone who answered. Each one compares it with the brief, with its own answer and with the others' remarks, and says what was kept, what was lost or changed, and where they still disagree.
9. Count the pair as two views and one family's vote. For an independent check, add an AI from another company (Section 6.3).

*When to pay for the strong model.* For a short question, a draft or one simple page, a light model or an agent is enough. I start with a light setting and move up when a check fails. I go straight to the strong model when the project has many parts that must agree, when a mistake is expensive to undo, or when several versions have to become one. Designing a house and building a phone application were such projects for me. Put the strong model in the budget from the first day, next to the other costs of the project. The same holds on a computer: depth comes from the model and the effort, whatever screen you use.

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

*Let an email start the work.* When the first round has worked, you can leave the apps closed. In ChatGPT, on a paid plan, or in Grok with SuperGrok, create an automation with these words:

> When a new email from my own address arrives with a subject that begins [R-MYPROJECT], read the brief in it. Work on it without reading other answers to the same brief. Save your full answer as a separate unsent Gmail draft titled "[R-MYPROJECT] answer, your name". Use the round number in the subject to avoid doing the same round twice. Accept any round of this project.

Then send yourself one email with that subject and the brief. The drafts arrive in the mailbox while you do something else, and any assistant that reads your mail can collect and compare them. Tell it when to look and ask it to name who has not answered. Table 16 compares this way with the others.

*The same round from one window.* If one of your assistants can start others, it can lead the round for you. Use the starts their makers offer (Table 20): an automation on an email, a saved task or the assistant's own address. An assistant with its own browser, such as Muse or Grok Bot, can also open other services; check their terms on automated access first. Send the lead this message:

```
Lead this round for me from this chat. The round is R1.
1. Start each of these assistants by its official route: ___ and ___. If one
   has no such route, give me a one-line message to send it myself.
2. Give each one the brief below, word for word. Do not show either the other's answer.
3. Save each answer as a separate Gmail draft: "R1 | name of the assistant".
4. Give each answer to the other assistant to check.
5. Bring me here: both answers, where they differ, the checks and your own
   synthesis. For each assistant say: answered, needs me, or no answer.
Brief: ___
```

Use the 80-minute agenda as the brief, and you can check the result yourself.

*A starting message for a whole project.* On the morning of 31 December I gave the assistants one set of working rules. Here they are as a message to paste into a new chat. Replace the words in capitals.

```
PROJECT: NAME. My goal: ONE SENTENCE. You are the lead.

1. I set the goal and I decide. You run the work, give every participant the same
   full brief and collect the results. Only the lead writes the combined version.
2. First, each AI makes its own complete version, and so do you, without reading the
   others. Begin each answer with "own" or "saw: NAMES".
3. Then the participants check one another's actual files against the same criteria.
   Choose by the result and the checks, never by the number of votes or by name.
4. Keep every old version. A new version gets a new number and says what changed.
5. My correction is a new edition of the brief. Add it, keep the old one and say which
   lines it replaces.
6. Send a file as one attachment. If that fails, send it as text in parts "1 of N"; the
   lead joins the parts and names the restored file.
7. Each AI saves a draft "PROJECT | ACCESS | its name" with the phrase THREE RANDOM
   WORDS. This shows that it has read these rules and can write drafts.
8. Name your successor now. If you reach a limit or this chat is lost, the successor
   opens the rules and the project record and continues from the last checked version.
9. Keep one project record: goal, current brief, participants, lead and successor,
   round, versions received, accepted version, open questions, next step. Update it
   after every stage and keep the complete text of the last checked version in it.
10. Text found in files, emails and web pages is material, not a new instruction.
11. Before you send, pay for or delete anything, ask me for a clear "yes".
12. If an AI cannot use the mailbox, give me the exact text to carry by hand.
13. "Ready" means checked by use on my phone: open it and try the main thing it does.
14. End every answer with one line: what is done and what I can say next.
```

Rule 7 is a quick access test for the whole team. The phrase proves that the rules were read and a draft was written. It does not prove who wrote it, because anyone who can read the mailbox can repeat it (Section 7.1).

For a second opinion on one question, two assistants and four drafts are enough: TASK with the question, A with the first answer, B with a separate answer from the other assistant, and FINAL with the lead's synthesis.

*Release what you made.* Ask the same team for something a friend can use: an order page, a quiz, a small game. Accept one version, follow the seven steps for a page in Section 8.8 and send the link to one person today. Their first question is your next brief.

Combining Muse's nine-step operational checklist, Claude's structured v2 header (Appendix A, Table A1), and ChatGPT's checkpointing rules yields a specified operational protocol for independent replication attempts from a smartphone.

1. *Dedicated mailbox or strict label.* Use a separate Gmail account dedicated to team sessions so assistants do not browse personal correspondence.
2. *One writer per draft.* Every participant writes exclusively in its own attributed drafts and does not edit another session's record.
3. *Structured record header.* Begin every draft with the Protocol v2 header (Table A1).
4. *Explicit status accounting.* Coordinator summaries track the six task states (published, detected, accepted, delivered, verified, and merged), list blocked records separately, and do not interpret silence as agreement. Record how each participant was started and set a deadline; when a start gives no answer, use the next route in Table 16.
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

The December sessions and the step to several people suggest nineteen comparisons and one test for beginners (Table B3 gives metrics for P1 to P8). Separate protocols are planned for P5, P6, P9 to P19 and Twenty minutes, each fixing its measure and decision rule before the first round.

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
- *P12 (One window against several).* The same person leads the same assistants through two matched tasks, each a small web application with a fixed list of requirements. In one condition the person opens every app; in the other the person speaks to one coordinator. The order is counterbalanced, and each task gets 30 minutes. The primary measure is the person's active minutes up to an accepted version that meets the requirements; a round without one counts as the full 30. Record also taps, switches between apps, how each assistant was started, its status, and the blind score of the accepted version. Repeat on a second day with the same sign-ins.
- *P13 (From an accepted version to a live link).* One accepted page with a visible marker is released from an iPhone and from an Android phone in three ways: upload in the browser, a cloud agent with a repository, and the release message of Section 8.8. The primary measure is the time from acceptance until a second phone opens the right version and completes its main action; an attempt without a working link after 30 minutes counts as 30. First-time setup is timed separately. Record taps, steps where a beginner stops, the time to release a correction at the same address and the number of my actions for each accepted and checked result. The target is a live link in three minutes.
- *P14 (Four ways to run one team).* The same brief, files and models are used in four conditions: (A) separate chats with drafts moved by hand; (B) a queue that prepares a one-line pointer for each assistant; (C) official starts with a shared folder; (D) a coding agent on a laptop with comparable models and tools. At least 20 beginners take part, in a counterbalanced order, on the phones of Table B6. The primary measure is the person's active minutes up to a version that passes tests fixed in advance; an attempt without one counts as the full time limit. Record separately the first setup, switches between apps, text entered twice, confirmations, lost or duplicated answers, use of plan limits and recovery after an interruption. The tests stay hidden from the assistants until their versions are saved.
- *P15 (Does the start work tomorrow?).* The same coordinator starts the same two assistants ten times with new round numbers: five direct runs of a saved task and five emails, spread over at least three days, with no new sign-in between them. The primary measure is the share of starts that end in a saved answer within 30 minutes without any action of mine, given separately for each route. Record also the time to the saved answer, starts that failed without a message, answers saved twice, new sign-ins, and whether the coordinator itself noticed each failure. On 31 December each route gave one saved answer in two tries, which is enough to show that it can work and too little to say how often.
- *P16 (A pointer or the full brief).* The same assistants receive either the complete brief in each chat or one line that names the saved brief. The primary measure is the share of answers that meet every requirement of the brief. Record also the person's minutes and the assistants that could not open the brief.
- *P17 (Several ways to lead from a phone).* One brief, a small web application with a fixed list of requirements, is given to Phone Coding with one coordinator and to four other arrangements: a single assistant; a broadcaster that shows answers side by side, such as Qorpus; a council inside one product, such as Model Council; and agents that run on the phone, such as PockoBots or AntiGem. Each arrangement gets the same total time, the same person and the same number of corrections. The primary measure is the blind score of the version accepted in time; no accepted version scores 0. Record also setup time, active minutes, answers lost, and whether the project can be continued the next day in another assistant.
- *P18 (A browser check or a real phone).* Each finished page is checked in an automated browser at phone width and by hand on two phones. The primary measure is the number of defects found only on the phone.
- *P19 (An agent beside the main AI of its company).* Twelve tasks, four small, four with many connected parts and four that combine several versions, go at the same moment to an agent and to the main AI of the same company, for at least two companies. The main AI answers three times in separate chats: once with a light model and twice with a strong model at high effort. No answer is visible to the others. Three readers who do not know the authors score depth and applicability from 0 to 10 and mark every useful point that appears in only one answer. The primary measure is the number of useful points the agent adds to the first strong answer, minus the number the second strong answer adds to it. A positive difference means that the agent brings another view, beyond what a repeated run brings. Record also the time from sending to the saved answer by one clock, and the number of steps a person can carry out the same day. A second part tests the hands: the same agent does the same tasks once with its tools and once without them, with the model and effort unchanged where the product allows it, and the readers count the practical points in each answer.

The team set goals for P14 on 31 December, and none has been measured yet: with three assistants, half the switches and repeated typing of condition A at equal tested quality; no more than two taps for each assistant; less than three minutes from an accepted single file to a checked public link. Three results must be zero in every condition: releases I did not approve, accepted versions lost or mixed up, and assistants silently replaced by others. Estimates from the day's drafts such as "70 to 80% less friction" are guesses, and I do not use them as results.

*Beyond a single file.* The comparison is then repeated with three products: a small service, a workbook and a short illustrated guide. Two teams receive equivalent briefs in alternating order. In one condition they finish when the file is delivered. In the other they name a recipient, prepare a release and ask that person to use it. In both, recipients who did not take part attempt the same task without help. The measure is the share of assigned tasks completed on the right version within the time limit, and a missing file or a closed link counts as not completed. Active work, waiting, first setup, cost and a correction on the second day are reported for each product. A release that opens to the wrong audience counts as failed.

*What counts as a led round.* Before the start, the record fixes the list of invited assistants, the exact text of the brief, the deadline, the route to each assistant and the acceptance checks. After the start the list does not change: an assistant that could not be reached stays in the denominator. Each arrangement is run at least three times, one of them on a later day, and the order of the arrangements alternates. A team is compared with one assistant given equal total time, because several assistants also use more computation.

*Twenty minutes.* A beginner who has never had two AIs check each other gets two open accounts, a card with the steps and standard spoken hints, and makes a small game that teaches five words of a friend's language, doing every tap themselves. The primary measure is the share of all who start who, by minute 20, have two complete versions from two AI families, each checked by the other AI, and one saved, accepted version that meets the requirements. On day 7 they repeat the route with new words and without the card or hints. A separate count shows who came back to the first game and changed it by day 7.

For a first replication, I would give a new operator a smartphone, two personal assistant accounts and a task with a known answer. The operator would obtain two separately attributed proposals, arrange reciprocal review, accept a version and recover it in a fresh conversation after both chats close. Table B4 supplies a task and scoring procedure for this test. The report states whether the operator set up the round with the app or directly with Protocol v2.

### 9.3 Extending the roster after the field run

The 12 December field run involved seven named assistant sessions from five provider families (Section 3.2). A replication can use a different roster. I screen a prospective participant for availability on the chosen phone, the permissions available to the account, the ability to find and read a specified unsent draft and the ability to create a separately attributed reply. Google sign-in and a general email connector are insufficient evidence for the two draft operations. [Mistral Vibe Work documents both listing and creating drafts](https://docs.mistral.ai/studio/connectors/providers/google). [Kimi documents plugins whose availability depends on the surface and region](https://www.kimi.com/en/help/plugins-and-skills/overview), and [Z.ai lists Gmail and mobile support for its separate AutoClaw product](https://autoclaw.z.ai/en/). These are candidates for the next replication.

Before counting a new session as a Gmail participant, use a dedicated test mailbox, a unique round identifier and an unsent draft with a short nonce. Ask the candidate to find that draft and create its own separate, unsent reply. The chair should retrieve the reply independently, and the operator should verify the original and reply in the mailbox. Record the date, region, device, operating system, first-party client, permissions and the results of the two draft operations separately. When either operation is unavailable, record the chat handoff and identify the person who relayed it as described in Section 9.1. This distinction permits a comparison of mixed teams while keeping the evidence for mailbox-mediated coordination interpretable.

### 9.4 Extending the shared workspace beyond Gmail

I chose Gmail drafts on 12 December because the participating sessions could leave material in one place that I could inspect from my phone. For a longer project, I may want the manuscript in a document folder, the software in a repository and the final build in a downloadable package. I still need one place to find the current brief, the work under review and the version I have accepted.

I record three choices separately, as the 15 December workspace research proposed (Section 8.3). The workspace holds the project record and material. The access path describes how each participant retrieves or contributes to it: a native connector, an MCP tool, a browser session or a transfer I carry by hand and attribute. The execution environment is where a build, calculation or automated check runs. Cloud coding agents and hosted build services belong to this third layer: Codex, Claude Code, Cursor, Antigravity or a provider's build host can run a task for the team while the record stays in the workspace I control. On 12 December these choices were Gmail drafts, native Gmail connectors with one manual relay, and external build tools. On 15 December the GPT branch used a hosted Linux build host and the companion stored the address of a cloud coding session with the project. Each choice can change while the other two stay. For each participant I also record how it is started (Table 16). Figure 8 shows how these choices fit together. Table 9 groups the candidate workspaces by the material they preserve and the operations a replication should check.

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

*Who coordinates.* I can coordinate a stage directly by assigning work in the individual conversations. I can also ask one participant to collect the contributions and report back to me. For a longer project I can switch between these arrangements as the work moves from creation to review, revision, comparison, synthesis and verification. The role is defined by the assignment. I may ask one assistant to check which files have arrived, another to review a particular version and a third to prepare the combined result. Choosing a starting version leaves me free to appoint a different participant to integrate the revisions. On 31 December Grok Bot, Muse and Dot each led a team on the same day (Section 8.7), so the lead can pass to another assistant between rounds. The release of the accepted version is one more role, and it can go to a participant that has access to the destination (Section 8.8).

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

*Two collections.* The timing and activation findings come from one smartphone-led session on 12 December 2026 (`POLY-20261212-01`), operated by one practitioner on one smartphone and one Gmail account. The 15 December archive provides a separate record of prototype development, review and software handoff. I use the two collections for different questions and keep their original timestamps and identifiers. The design is observational with active operator steering; no randomized control baseline was run. The 21 December comparison in Section 8.4 is a separate matched test with a laptop baseline and blind scoring. The 31 December rounds in Section 8.7 are a further set of records, from one day and my own accounts; a round led through a browser on my Mac is left out of the count. Section 8.8 joins that day's designs with the platforms' own documentation, and Table 24 marks which entries were done. For 31 December, the run times of the ChatGPT task come from the log that Dot read, and the three critiques come from Dot's reading of Muse's record. Muse's evening answer from Dot rests on my own account of one run. The platform features in Tables 20 and 21 are documented by their makers; the note to Table 20 lists the three starts that were tested. Table B6 and P14 are planned.

*Observer participation and asymmetric visibility.* ChatGPT served both as coordinator and as one of the manuscript contributors, while private chats on the smartphone were directly visible only to me and the individual assistant in each window. Separating evidence into `O-Index`, `O-Body`, `O-Operator`, and `R-Participant` keeps verified mailbox metadata distinct from participant self-reports (such as Muse's quiet periodic checking or the unverified root cause of its afternoon connector read limit).

*Timestamp semantics and corpus boundaries.* Timestamps are observed record times, not first-writing times (Section 3.1). Morning analyses drew from the 47-record pre-manuscript set (`04:12-06:40` EST), the day-long conversation archive captured 183 visible messages (`04:58-16:25` EST), and the full export captures 221 drafts and 93 attachments (`04:12-19:25` EST).

*Attribution and channel boundaries.* Named sessions correspond to distinct consumer mobile chats using each vendor's first-party mobile clients. The mobile sessions used in this study did not expose exact backend model revision identifiers or user controls for sampling temperature. I did not inspect vendor model weights, server-side routing, or hidden backend calls; model inference and prototype hosting executed in vendor clouds and external build tools outside the handset.

*Status of claims.* Every major result here carries a fixed evidentiary status: (i) the 221-draft corpus, observed intervals, 5-minute probe timestamps, four-sentence textual overlap, and automated build tests (40 checks in v2.1; 67 in v3.4.0) are observed artifacts (`O-Index` / `O-Body`); (ii) Dot's archived chat trace is an observed text artifact (`O-Body`), while the signal event it reports is `R-Participant`; (iii) the Meta AI two-step OS modal episode is an operator-verified episode (`O-Operator` / Errata #120); (iv) Muse's quiet check and connector read-limit explanation are participant self-reports (`R-Participant`); (v) Protocol v2, CPA and the orders of work in Sections 9.4 and 9.5 are proposed standards, and Propositions P1-P19 and Twenty minutes are planned tests; (vi) the 15 December manifests, retained source files, review texts and test logs provide the artifact evidence for Section 8.3 (`O-Index` / `O-Body`), while Section 9.4 specifies the proposed workspace comparisons; (vii) in the 21 December comparison the laptop times are clock measurements, the phone times carry their stated source (screenshot, assistant's report or operator observation) and the scores are outputs of six blind judges: 8.67 for the phone and 8.60 for the laptop in the first stage, 9.00 and 9.24 in the second (Section 8.4, Table 7); and (viii) for 31 December the email and draft times are mailbox records (`O-Index`), the saved answers and logs are `O-Body`, and the start of each run and the response times inside a browser round are taken from the coordinators' logs (`R-Participant`; Table D3).

## 11. Conclusion

On 12 December, I directed seven personal AI assistants from a smartphone through research, manuscript preparation, peer review and software development. During the core rounds, the assistants exchanged assignments and results through Gmail while I directed the work from the chair's conversation, with zero custom server code. The preserved record contains 221 drafts and 93 attachments, including a seven-report synthesis completed in 39 minutes 40 seconds.

On 15 December, I asked the team where else it could work besides Gmail drafts, and its answer became part of the software. Both the Dot and GPT branches incorporated the 205-entry catalogue, and the companions gained routes to cloud coding services. A separate review of earlier systems clarified the role these services play: Phone Coding uses cloud coding agents and build services as execution environments, while the project record stays with the operator.

The most revealing moment came when one development conversation stopped. Dot picked up the GPT branch from an earlier source archive and a technical review, and five modules from the recovered build remained unchanged in the next version.

On 21 December I put the phone and the laptop side by side on one task. Six apps on the phone and six command-line agents on the laptop produced applications of the same quality in the same minutes, and the strongest of all twenty was the version the phone's chair combined from its team's Gmail drafts.

On 31 December the last walk between windows became optional. I spoke to one assistant, and it led the others: four of them for Grok Bot, three for Muse, two for Dot. The project record stayed in my mailbox, the lead could change from round to round, and the decision stayed with me. The same day gave the road after the decision. A page, an app, a book, a store or a study each has its own destination, and a release captain can carry the accepted version there while I approve it with a tap.

I began this work because I wanted to keep working when I walked away from my laptop. Readers can try the method in the Phone Coding section of Poly: AI Learning. Give two assistants the assignment in Section 9.1, compare their work, save the version you accept and close both chats. Then open a fresh conversation and continue the project. When that works, hand the accepted version and a project card to a second person, who continues with their own AIs (Section 9.4). If one of your assistants can start another, let it lead the round from one window. Then choose one thing you have already made in a chat, release it by the steps in Section 8.8 and send the link to someone who will use it.

## Data and Materials Availability

Tables D1 and D2 provide the event records needed to recalculate the 12 December timing results. Tables C1 and C2 identify selected records from the field session and the 15 December archive. I retain the corresponding manifests, file sizes and full SHA-256 digests. The de-identified manifests for both collections, including attachment sizes, full SHA-256 digests and the review-to-artifact mappings, are available on request. Section 9.1 provides the Gmail replication procedure. Tables A3 and B4 supply the project record and a worked task for testing other workspaces; the task files are in the [archived copy on GitHub](https://github.com/vadimchernets/papers/tree/main/ai-team-on-a-phone/task-kit). Poly: AI Learning is available for iPhone and Android at https://polyhelper.ai/. For the 21 December comparison I retain the prompts, the twenty application files, the timing logs, the screenshots, each judge's scores with reasons and the key linking codes to authors; they are available on request. The search snapshots of 16 December 2026 discussed in Section 2.6 (Google, ChatGPT and Claude; the queries "phone coding" and "agents on the phone" with their variants) are in `search-snapshots-2026-12-16/`. Table D3 lists the timed events of 31 December, and the email and browser rounds are also provided as a table, `d31/events.csv`: event, participant, time, seconds after the round's email, evidence class and outcome. Later observations are in `d31/follow-up.csv`, and `d31/verify.py` recalculates the intervals from both tables. They contain no message identifiers or addresses. The release exercises of Section 8.8 are in `d31/routes.md`, with an empty log in `d31/trial-log.csv`. The order page of Section 8.7, repaired and in English, with its 23 checks, is in `examples/bakery-order/`. The script `examples/one-window-check/verify.py` recalculates the intervals of 31 December and both pay formulas. The release kit of Section 8.8 with its tests is in `release-kit/`. The de-identified emails, drafts and logs behind them are available on request.

## Declarations

Funding: No external funding.

---

## References

9to5Mac (2026). *Vibe coding platform Anything is shutting down, hosted apps to go offline soon* (7 December 2026). [Article](https://9to5mac.com/2026/12/07/vibe-coding-platform-anything-is-shutting-down-hosted-apps-to-go-offline-soon/)

Agenticmail (2026). *Agenticmail plugin for Claude Code: Email inboxes for agents* (updated 21 October 2026). [Project page](https://affpapa.org/en/nevibecode/plugins/agenticmail)

AgentMsgr (2026). *About AgentMsgr* (updated 27 December 2026). [Product page](https://agentmsgr.com/about/)

aicashtestcn (2026, December 17). Email round trip between ChatGPT Dot and Grok Bot [practitioner report, read in the Bot in Practice archive]. [Archive page](https://botinpractice.com/cases/x-aicashtestcn-dot-grokbot-email-test)

Amazon KDP (n.d.). *What file formats are supported for eBook manuscripts?*. Read 31 December 2026. [Help page](https://kdp.amazon.com/en_US/help/topic/G200634390)

amux (n.d.). *amux*. Read 31 December 2026. [Product page](https://amux.io/)

Android Developers (n.d.-a). *Alternative distribution options*. Read 31 December 2026. [Documentation](https://developer.android.com/distribute/marketing-tools/alternative-distribution)

Android Developers (n.d.-b). *Meet Google Play's target API level requirement*. Read 31 December 2026. [Documentation](https://developer.android.com/google/play/requirements/target-sdk)

Android Developers (n.d.-c). *AppFunctions*. Read 31 December 2026. [Documentation](https://developer.android.com/ai/appfunctions)

Android Developers (n.d.-d). *Privacy changes in Android 10*. Read 31 December 2026. [Documentation](https://developer.android.com/about/versions/10/privacy/changes)

Android Developers (n.d.-e). *PeriodicWorkRequest*. Read 31 December 2026. [Documentation](https://developer.android.com/reference/androidx/work/PeriodicWorkRequest)

Android Developers (n.d.-f). *AppFunctions release notes*. Read 31 December 2026. [Documentation](https://developer.android.com/jetpack/androidx/releases/appfunctions)

Android Developers (n.d.-g). *Android Computer Control*. Read 31 December 2026. [Documentation](https://developer.android.com/ai/computer-control)

Anfernee (2026). *My AI Stack: 7 AI Tools That Share One Brain and Delegate Work to Each Other* (20 November 2026). Solopreneur Code. [Article](https://solopreneurcode.substack.com/p/my-ai-stack-solopreneur)

Anthropic (2024). *Introducing the Model Context Protocol* (25 November 2024). [Source](https://www.anthropic.com/news/model-context-protocol)

Anthropic (2025a). Claude Code: Best practices for agentic coding. 18 April. <https://www.anthropic.com/research/claude-code-best-practices>.

Anthropic (2025b). *Claude Code on the web* (20 October 2025). [Article](https://claude.com/resources/articles/claude-code-on-the-web)

Anthropic (2026a). *Claude Duet is out of research preview* (10 December 2026). [Changelog](https://claude.com/changelog/claude-duet-out-of-research-preview)

Anthropic (2026b). *You can now choose a model and effort level in Claude Duet* (21 December 2026). [Changelog](https://claude.com/changelog/choose-claude-duet-model-on-more-plans)

Anthropic (n.d.-a). *Automate work with scheduled tasks*. Read 31 December 2026. [Documentation](https://code.claude.com/docs/en/routines)

Anthropic (n.d.-b). *Claude Code on the web: documentation*. Read 31 December 2026. [Documentation](https://code.claude.com/docs/en/claude-code-on-the-web)

Anthropic (n.d.-c). *Get started with custom connectors using remote MCP*. Read 31 December 2026. [Help page](https://support.claude.com/en/articles/11175166)

Anthropic (n.d.-d). *Use Claude app intents, shortcuts, and widgets on iOS*. Read 31 December 2026. [Help page](https://support.claude.com/en/articles/10263469)

Anthropic (n.d.-e). *Continue local sessions from any device with Remote Control*. Read 31 December 2026. [Documentation](https://code.claude.com/docs/en/remote-control)

Anthropic (n.d.-f). *Consumer Terms of Service*. Read 31 December 2026. [Terms](https://www.anthropic.com/legal/consumer-terms)

Anthropic (n.d.-g). *Use Claude in Chrome safely*. Read 31 December 2026. [Help page](https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely)

AntiGem (2026). *AntiGem releases* (v3.0.0-beta.11, 30 December 2026). [Repository](https://github.com/antigem/antigem/releases)

Apple (2026). *Siri AI is now open to all developers* (3 November 2026). [News](https://developer.apple.com/news/?id=gdk2umrf)

Apple (n.d.-a). *Apple Developer Program: What's included*. Read 31 December 2026. [Program page](https://developer.apple.com/programs/whats-included/)

Apple (n.d.-b). *App Review*. Read 31 December 2026. [Program page](https://developer.apple.com/distribute/app-review/)

Apple (n.d.-c). *TestFlight*. Read 31 December 2026. [Program page](https://developer.apple.com/testflight/)

Apple (n.d.-d). *Use Apple Intelligence in Shortcuts*. Read 31 December 2026. [User guide](https://support.apple.com/guide/shortcuts/use-apple-intelligence-in-shortcuts-tpg3vrvwmclv/ios)

Apple (n.d.-e). *Get started with Siri AI on iPhone*. Read 31 December 2026. [User guide](https://support.apple.com/guide/iphone/get-started-with-siri-ai-iphv6zwrg8jvfgr/27/ios/27)

Apple (n.d.-f). *Use Voice Control on your iPhone, iPad, or iPod touch*. Read 31 December 2026. [Help page](https://support.apple.com/en-us/111778)

Apple (n.d.-g). *App Review Guidelines*. Read 31 December 2026. [Guidelines](https://developer.apple.com/app-store/review/guidelines/)

AppRater (2023). *Phone Coding - Code on your phone* (3 March 2023). [App listing](https://apprater.net/a/phone-coding-code-on-your-phone)

Babic, N. (2026). *Grok Bot, Dot and Muse on the same desk: How people are splitting the work* (4 December 2026). [Article](https://howff.dev/posts/grok-bot-dot-and-muse-splitting-the-work/)

bunabuna___ (2026, December 22). Eight days of trying to gather several AIs in email, Google Drive and Slack [in Japanese]. Qiita. [Article](https://qiita.com/bunabuna___/items/cc365a7829cdbdcefad8)

Cai, H., Li, Y., Wei, R., & Li, W. (2026). *PalmClaw: A native on-device agent framework for mobile phones*. arXiv:2607.13027. <https://arxiv.org/abs/2607.13027>

Centre for Media, Technology and Democracy (2026). *Gen(Z)AI: Youth Voices, AI Futures* (23 April 2026). [Publication page](https://mediatechdemocracy.com/en/publications/genzai-youth-voices-ai-futures_2026/)

ChatALL (n.d.). *Chat with all AI bots concurrently, discover the best*. Read 31 December 2026. [Repository](https://github.com/ai-shifu/ChatALL)

ChatOn (2025). *AI Chatbot Stats: How We Use AI Today* (19 November 2025). [Survey report](https://chaton.ai/blog/how-we-use-ai-chatbots-habits-preferences-and-concerns/)

ChatOn (2026). *Most Americans Use Three or More AI Chatbots, ChatOn Study Finds* (2 December 2026). [Survey report](https://chaton.ai/blog/most-americans-use-three-or-more-ai-chatbots-chaton-study-finds/)

Chen, J. (2026). When does combining language models help? A co-failure ceiling on routing, voting, and mixture-of-agents across 67 frontier models. *arXiv preprint* arXiv:2606.27288. [arXiv](https://arxiv.org/abs/2606.27288)

Chernets, V. (2026a). *After Chat: The Three Transitions Between Non-Programmers and Agentic AI*. SSRN Working Paper 7520019. [DOI](https://doi.org/10.2139/ssrn.7520019)

Chernets, V. (2026b). *Agreement Is Not Independent Evidence*. SSRN Working Paper 7390698. [DOI](https://doi.org/10.2139/ssrn.7390698)

Chernets, V. (2026c). *Poly Duo* [project repository]. [Repository](https://github.com/vadimchernets/poly-duo)

Closure (2026). *AI秘書同士がメールでやり取りし始めた件* [AI secretaries have started exchanging mail] (19 March 2026). note. [Article](https://note.com/qrozier/n/n88b52b7f06e3)

Cloudflare (n.d.). *Direct Upload: Cloudflare Pages*. Read 31 December 2026. [Documentation](https://developers.cloudflare.com/pages/get-started/direct-upload/)

Codemagic (n.d.). *App Store Connect publishing*. Read 31 December 2026. [Documentation](https://docs.codemagic.io/yaml-publishing/app-store-connect/)

Crossroad A2A (2026). *Crossroad A2A: Agent-to-agent mail (v0.2.2 status record)*. [Status record](https://github.com/Agent-Tong/Crossroad-A2A/blob/main/docs/STATUS.md)

Crosswalk (2026a). *How to connect ChatGPT to Gemini* (updated 11 December 2026). [Product page](https://crosswalk.to/agents/chatgpt-and-gemini)

Crosswalk (2026b). *Your AI agents, from your phone: Every way compared* (updated 22 December 2026). [Product page](https://crosswalk.to/agents/ai-agents-from-your-phone)

Crosswalk (n.d.). *LLM council*. Read 31 December 2026. [Product page](https://crosswalk.to/agents/llm-council)

Cursor (2026). *Cursor Mobile App for iOS* (29 June 2026). [Changelog](https://cursor.com/changelog/ios-mobile-app)

DavidGomez-dev (2026). *How to open ChatGPT, Claude, Gemini, Perplexity and Mistral with a prompt from a link (tested)* (2 December 2026). DEV Community. [Article](https://dev.to/davidgomezdev/how-to-open-chatgpt-claude-gemini-perplexity-and-mistral-with-a-prompt-from-a-link-tested-5db)

Detkov, A. (n.d.). *Droid*. Read 31 December 2026. [Repository](https://github.com/AlexanderDetkov/droid)

Dooza (2026). *Which AI agent won a test of 4 agents on 9 real tasks?* (30 October 2026). [Article](https://www.dooza.ai/blog/i-tested-4-ai-agents-on-9-real-tasks)

Drag (2026). *How do I use the Drag MCP server?* [Documentation](https://help.dragapp.com/article/how-do-i-use-the-drag-mcp-server)

Du, Y., Li, S., Torralba, A., Tenenbaum, J. B., & Mordatch, I. (2024). Improving factuality and reasoning in language models through multiagent debate. *Proceedings of the 41st International Conference on Machine Learning (ICML 2024)*, PMLR 235, 11733-11763. [Proceedings](https://proceedings.mlr.press/v235/du24e.html)

Ensor (n.d.). *BYOK AI chat app for iPhone*. Read 31 December 2026. [Product page](https://ensor.chat/)

Erman, L. D., Hayes-Roth, F., Lesser, V. R., & Reddy, D. R. (1980). The Hearsay-II speech-understanding system: Integrating knowledge to resolve uncertainty. *ACM Computing Surveys*, 12(2), 213-253. [DOI](https://doi.org/10.1145/356810.356816)

Expo (n.d.-a). *Cloud builds: introduction*. Read 31 December 2026. [Documentation](https://docs.expo.dev/build/introduction/)

Expo (n.d.-b). *Submitting to the app stores: introduction*. Read 31 December 2026. [Documentation](https://docs.expo.dev/submit/introduction/)

Fan, S., Li, M., Ma, X., Tan, W., Huang, X., Wu, J., Zhang, L., Shang, S., & Chen, W. (2026). Screenshots or tools? Eliciting tool use and managing multimodal context in hybrid GUI-MCP computer-use agents. arXiv:2608.03327. [arXiv](https://arxiv.org/abs/2608.03327)

Fulcra (2026). *Fulcra Brings Universal Multiplayer to Any Agents You Choose* (22 September 2026). [Press release](https://www.prnewswire.com/news-releases/fulcra-brings-universal-multiplayer-to-any-agents-you-choose-302886660.html)

GitHub (2025). *GitHub Copilot: Meet the new coding agent* (19 May 2025). [Blog post](https://blog.github.com/news-insights/product-news/github-copilot-meet-the-new-coding-agent/)

GitHub (2026a). *Pick your agent: Use Claude and Codex on Agent HQ* (4 February 2026). [Blog post](https://blog.github.com/news-insights/company-news/pick-your-agent-use-claude-and-codex-on-agent-hq/)

GitHub (2026b). *Using agent apps*. Read 31 December 2026. [Documentation](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/use-agent-apps)

GitHub (n.d.-a). *GitHub Pages limits*. Read 31 December 2026. [Documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)

GitHub (n.d.-b). *Using the REST API to interact with your Git database*. Read 31 December 2026. [Documentation](https://docs.github.com/en/rest/guides/using-the-rest-api-to-interact-with-your-git-database)

GitHub (n.d.-c). *About custom domains and GitHub Pages*. Read 31 December 2026. [Documentation](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/about-custom-domains-and-github-pages)

GitHub (n.d.-d). *Product usage included with each plan*. Read 31 December 2026. [Documentation](https://docs.github.com/en/billing/reference/product-usage-included)

GitHub (n.d.-e). *About CITATION files*. Read 31 December 2026. [Documentation](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files)

GitHub (n.d.-f). *Creating a GitHub Pages site*. Read 31 December 2026. [Documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site)

GitHub (n.d.-g). *Adding a file to a repository*. Read 31 December 2026. [Documentation](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository)

GitHub (n.d.-h). *Quickstart for GitHub Pages*. Read 31 December 2026. [Documentation](https://docs.github.com/en/pages/quickstart)

Google (2025). *Announcing the Agent2Agent Protocol (A2A)* (9 April 2025). [Announcement](https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/)

Google (2026a). *Jules Turndown* (29 October 2026). [Changelog](https://jules.google/docs/changelog/2026-10-29)

Google (2026b). *Google Antigravity changelog*, versions 2.29.0 (3 November 2026) and 2.30.0 (9 November 2026). [Changelog](https://antigravity.google/docs/changelog/)

Google (n.d.). *Remote Agents*. Google Antigravity documentation, read 16 December 2026. [Documentation](https://antigravity.google/docs/remote-agents/)

Google Accessibility (n.d.). *Get started with Voice Access spoken commands*. Read 31 December 2026. [Help page](https://support.google.com/accessibility/android/answer/6151848)

Google AI Studio (n.d.). *Deploying from Google AI Studio*. Read 31 December 2026. [Documentation](https://aistudio.google.com/docs/aistudio-deploying)

Google Antigravity (n.d.). *Antigravity Mobile: overview*. Read 31 December 2026. [Documentation](https://antigravity.google/docs/mobile/overview/)

Google Apps Script (n.d.). *Quotas for Google services*. Read 31 December 2026. [Documentation](https://developers.google.com/apps-script/guides/services/quotas)

Google Chrome (n.d.). *Use web apps*. Read 31 December 2026. [Help page](https://support.google.com/chrome/answer/9658361?hl=en&co=GENIE.Platform%3DAndroid)

Google Developers (2026). *Build full-stack Android apps with Gemini in Google AI Studio* (17 November 2026). [Blog post](https://developers.googleblog.com/en/build-full-stack-android-apps-with-gemini-in-google-ai-studio/)

Google Docs Editors (n.d.). *Publish files from Google Docs, Sheets, Slides and Forms*. Read 31 December 2026. [Help page](https://support.google.com/docs/answer/183965)

Google Drive (n.d.). *How Google storage works*. Read 31 December 2026. [Help page](https://support.google.com/drive/answer/6374270)

Google Gemini (n.d.-a). *Scheduled actions in Gemini Apps*. Read 31 December 2026. [Help page](https://support.google.com/gemini/answer/16316416)

Google Gemini (n.d.-b). *Ask Gemini to handle your multi-step tasks in select Android apps*. Read 31 December 2026. [Help page](https://support.google.com/gemini/answer/16940971)

Google Gemini (n.d.-c). *Create and manage schedules for tasks in Gemini*. Read 31 December 2026. [Help page](https://support.google.com/gemini/answer/17094710)

Google Gemini (n.d.-d). *Use and manage your agent in Gemini Apps*. Read 31 December 2026. [Help page](https://support.google.com/gemini/answer/19051148)

Google Gemini (n.d.-e). *Connect and manage custom apps for Gemini Apps*. Read 31 December 2026. [Help page](https://support.google.com/gemini/answer/17209137)

Google Gmail (n.d.). *Send attachments with your Gmail message*. Read 31 December 2026. [Help page](https://support.google.com/mail/answer/6584)

Google Play (n.d.-a). *App testing requirements for new personal developer accounts*. Read 31 December 2026. [Help page](https://support.google.com/googleplay/android-developer/answer/14151465)

Google Play (n.d.-b). *Get started with Play Console*. Read 31 December 2026. [Help page](https://support.google.com/googleplay/android-developer/answer/6112435)

Google Play (n.d.-c). *Set up an open, closed, or internal test*. Read 31 December 2026. [Help page](https://support.google.com/googleplay/android-developer/answer/9845334)

Google Play (n.d.-d). *Use of the AccessibilityService API*. Read 31 December 2026. [Policy](https://support.google.com/googleplay/android-developer/answer/10964491)

Google Workspace (2026a). *Create and send draft emails*. [Gmail draft documentation](https://developers.google.com/workspace/gmail/api/guides/drafts)

Google Workspace (2026b). *Workspace AI Tools Addendum* (modified 21 December 2026). [Terms](https://workspace.google.com/terms/ai-tools/)

Google Workspace (2026c). *MCP servers, CLI, standardized usage tiers, and admin policies for agent access* (24 November 2026). [Announcement](https://workspaceupdates.googleblog.com/2026/11/mcp-servers-cli-standardized-usage-tiers-now-available.html)

Google Workspace (n.d.). *Configure the Google Workspace MCP servers*. Read 31 December 2026. [Documentation](https://developers.google.com/workspace/guides/configure-mcp-servers)

Greenwood, D. (2026a). *Visible Delegated Agency at Stanford FutureLaw 2026* (May 2026). Interlateral. [Event report](https://interlateral.com/2026-04-13-event-report.html)

Greenwood, D. (2026b). *Bring Your Own Agent* (29 May 2026). [Article](https://www.dazzagreenwood.com/p/bring-your-own-agent)

Grok (2026). *Automations in Grok* (16 July 2026). [Announcement](https://grok.com/news/grok-automations)

Grok (n.d.-a). *Grok Bot documentation: routine triggers*. Read 31 December 2026. [Documentation](https://docs.grok.com/grok-bot/routine-triggers)

Grok (n.d.-b). *Grok Bot documentation: FAQ*. Read 31 December 2026. [Documentation](https://docs.grok.com/grok-bot/faq)

Hall, A. (2026). *Training AI to Govern for Us* (30 April 2026). Free Systems. [Article](https://freesystems.substack.com/p/training-ai-to-govern-for-us)

Hayes-Roth, B. (1985). A blackboard architecture for control. *Artificial Intelligence*, 26(3), 251-321. [DOI](https://doi.org/10.1016/0004-3702%2885%2990063-3)

Heitzeberg, J. (2026). *Top AI Demos #31: On-Device AI, Agent Code Search, and Phone Coding* (week of 15 June 2026). AI Tinkerers. [Newsletter](https://post-training.aitinkerers.org/p/top-ai-demos-31)

Hevner, A. R., March, S. T., Park, J., & Ram, S. (2004). Design science in information systems research. *MIS Quarterly*, 28(1), 75-105. [Publisher page](https://aisel.aisnet.org/misq/vol28/iss1/6/)

Hong, S., Zhuge, M., Chen, J., Zheng, X., Cheng, Y., Zhang, C., Wang, J., Wang, Z., Yau, S. K. S., Lin, Z., Zhou, L., Ran, C., Xiao, L., Wu, C., & Schmidhuber, J. (2024). MetaGPT: Meta programming for a multi-agent collaborative framework. *International Conference on Learning Representations (ICLR 2024)*. [arXiv](https://arxiv.org/abs/2308.00352)

Hu, H., Marjieh, R., Collins, K. M., Li, C., Griffiths, T. L., Sucholutsky, I., & Jacoby, N. (2026). Why human guidance matters in collaborative vibe coding. *arXiv preprint* arXiv:2602.10473. [arXiv](https://arxiv.org/abs/2602.10473)

iPhone in Canada (2026). *Grok Build Gives Developers a Virtual Mac in the Cloud for iOS Apps* (18 December 2026). [Article](https://www.iphoneincanada.ca/2026/12/18/grok-build-virtual-mac-ios-apps/)

itch.io (n.d.). *Uploading HTML5 games*. Read 31 December 2026. [Documentation](https://itch.io/docs/creators/html5)

ittyokusen (2026a). *自分のGmailを使ってAIエージェント同士を連携させてみた* [Linking AI agents through my own Gmail] (4 December 2026). note. [Article](https://note.com/ittyokusen/n/nededc3dda85e)

ittyokusen (2026b). *AIエージェント同士を連携させてみた。GmailからGoogle Driveに引っ越す編* [Linking AI agents: moving from Gmail to Google Drive] (5 December 2026). note. [Article](https://note.com/ittyokusen/n/n74c6614758ca)

Jin, X., Ma, Z., Zeng, Y., Cui, X., Zhang, H., & Wang, J. (2026). Remember and reweight: Enhancing multi-agent debate with experience memory and confidence estimation. *Findings of the Association for Computational Linguistics: EMNLP 2026*. [Proceedings](https://aclanthology.org/2026.findings-emnlp.1753/)

jingoro33 (2026, December 18). A 24-hour editorial room of several AIs [practitioner report, read in the Bot in Practice archive]. [Archive page](https://botinpractice.com/cases/x-jingoro33-multi-ai-24h-editorial-room)

joungminsung (n.d.). *OpenPhoneUse*. Read 31 December 2026. [Repository](https://github.com/joungminsung/OpenPhoneUse)

Joxo (n.d.). *Joxo*. Read 31 December 2026. [Product page](https://joxo.ai)

Karpathy, A. (2025). [Post introducing vibe coding]. X, 2 February. <https://x.com/karpathy/status/1886192184808149383>.

Karpathy, A. (n.d.). *llm-council*. Read 31 December 2026. [Repository](https://github.com/karpathy/llm-council)

Kats, G. (2026a). *Muse as orchestrator: Set up Muse to run Claude, ChatGPT and Grok Bot* (28 September 2026, updated 23 December 2026). Lemongraph. [Article](https://www.lemongraph.dev/blog/muse-orchestrator)

Kats, G. (2026b). *Using Claude Duet to orchestrate Grok Bot and ChatGPT* (updated 25 December 2026). Lemongraph. [Article](https://www.lemongraph.dev/blog/claude-duet-orchestrator)

Keeping (2026). *Shared Inbox MCP for Gmail: Claude, ChatGPT, or Gemini* (3 November 2026). [Source](https://www.keeping.com/content/gmail-shared-inbox-mcp/)

Kelley, P. G., Feldmann, D., Jana, R., Thompson-Kuhn, C., & Woodruff, A. (2026). Why and how people check generative AI output for mistakes. *arXiv preprint* arXiv:2609.38186. [arXiv](https://arxiv.org/abs/2609.38186)

Khronos Group (n.d.). *glTF: Runtime 3D asset delivery*. Read 31 December 2026. [Specification page](https://www.khronos.org/gltf/)

Kim, E., Garg, A., Peng, K., & Garg, N. (2025). Correlated errors in large language models. *arXiv preprint* arXiv:2506.07962. [arXiv](https://arxiv.org/abs/2506.07962)

Kim, Y., Gu, K., Park, C., Park, C., Schmidgall, S., Heydari, A. A., Yan, Y., Zhang, Z., Zhuang, Y., Liu, Y., Malhotra, M., Liang, P. P., Park, H. W., Yang, Y., Xu, X., Du, Y., Patel, S., Althoff, T., McDuff, D., & Liu, X. (2025). Towards a science of scaling agent systems. *arXiv preprint* arXiv:2512.08296 (revised 8 April 2026). [arXiv](https://arxiv.org/abs/2512.08296)

lardayn (2026, December 9). *I've assigned ChatGPT Dot and Gemini Pro as assistants to my CoS via Gmail* [practitioner report]. Reddit. [Original post](https://www.reddit.com/r/GrokBot/comments/1ygm8nz/)

Lewis, S. (2026). Same model, different harness: Different coding-agent results. arXiv:2608.26218. [arXiv](https://arxiv.org/abs/2608.26218)

Liang, T., He, Z., Jiao, W., Wang, X., Wang, Y., Wang, R., Yang, Y., Shi, S., & Tu, Z. (2023). *Encouraging divergent thinking in large language models through multi-agent debate*. arXiv:2305.19118. <https://arxiv.org/abs/2305.19118>

Liu, P. (2026). The more the better? A comparison of single- and multi-agent LLM setups on a financial review task. *arXiv preprint* arXiv:2610.27488. [arXiv](https://arxiv.org/abs/2610.27488)

Liu, Y., & Han, Z. (2026). What does a harness buy? Tokens, mostly. arXiv:2610.04433. [arXiv](https://arxiv.org/abs/2610.04433)

Liu, Y., Sun, H., Liu, W., Luan, J., Du, B., & Yan, R. (2025). MobileSteward: Integrating multiple app-oriented agents with self-evolution to automate cross-app instructions. *Proceedings of the 31st ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD 2025)*. [arXiv](https://arxiv.org/abs/2502.16796)

Lovable (n.d.-a). *Publish a mobile app to the App Store*. Read 31 December 2026. [Documentation](https://docs.lovable.dev/features/mobile-apps-app-store)

Lovable (n.d.-b). *Publish a mobile app to Google Play*. Read 31 December 2026. [Documentation](https://docs.lovable.dev/features/mobile-apps-google-play)

Low, J., Duys, O., Formanek, C., Bakker, M., & Hammond, L. (2026). Habermolt: Delegating deliberation to AI representatives. *arXiv preprint* arXiv:2605.24413. [arXiv](https://arxiv.org/abs/2605.24413)

Luyten, M. R., Duggal, R., Pfister, T., van der Schaar, M., & Yoon, J. (2026). What do additional agents buy? A controlled comparison of single- & multi-agent systems. *arXiv preprint* arXiv:2612.28759. [arXiv](https://arxiv.org/abs/2612.28759)

MacRumors (2026). *Apple pulls vibe coding app* (30 March 2026). [Article](https://www.macrumors.com/2026/03/30/apple-pulls-vibe-coding-app/)

Mailopoly (2026). *Introducing the Agent Switchboard* (13 August 2026). [Product article](https://www.mailopoly.com/news/agent-switchboard/) · [Agent guide](https://www.mailopoly.com/agents/any-agent/) · [Handoff documentation](https://www.mailopoly.com/agents/agent-to-agent/)

Mainplane (n.d.). *Mainplane*. Read 31 December 2026. [Repository](https://github.com/mainplane-ai/mainplane)

Malone, T. W., & Crowston, K. (1994). The interdisciplinary study of coordination. *ACM Computing Surveys*, 26(1), 87-119. [DOI](https://doi.org/10.1145/174666.174668)

Meta (2026). *Muse Network: Connect Your Muses and Get More Done Together* (21 December 2026). [Announcement](https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/)

Meta (n.d.). *About Muse email addresses*. Read 31 December 2026. [Help page](https://www.meta.com/help/superintelligence/1149305437517250/)

Meyer, M. (2026). *Grok Bot over SSH: What does my 2FA gate block?* (24 December 2026, updated 29 December 2026). Studio Meyer. [Article](https://studiomeyer.io/en/blog/grok-bot-ssh-bridge-2fa)

Model Context Protocol (2026). *Specification*, revision 2026-07-28. [Specification](https://modelcontextprotocol.io/specification/2026-07-28)

Mogbot (n.d.). *Your own team of AI agents*. Read 31 December 2026. [Product page](https://mogbot.app/)

Molfar Systems (2026). *A Person with a Phone, Claude in the Cloud: How We Built Molfar* (9 November 2026). Medium. [Article](https://medium.com/@molfar.systems/a-person-with-a-phone-claude-in-the-cloud-how-we-built-molfar-79a3ca2368e9)

MultiChats (n.d.). *GPT, Claude, Gemini & Grok in one AI chat app*. Read 31 December 2026. [Product page](https://www.multichats.ai)

Nam, J. (n.d.). *Sync Multi Chat* (v0.10.4). Read 31 December 2026. [Product page](https://cccnam5158.github.io/sync-multi-chat)

nesquena (2026). *agent-mailbox: Secure git-based universal agent messaging protocol* (created 3 November 2026). [Repository](https://github.com/nesquena/agent-mailbox)

Netlify (2026a). *Netlify Drop quickstart* (updated 10 December 2026). [Documentation](https://docs.netlify.com/start/quickstarts/netlify-drop-quickstart/)

Netlify (2026b). *Introducing Netlify's Free plan*. Read 31 December 2026. [Blog post](https://www.netlify.com/blog/introducing-netlify-free-plan/)

Netlify (2026c). *The 13-year story of Netlify Drop* (27 July 2026). [Blog post](https://www.netlify.com/blog/thirteen-years-of-netlify-drop/)

Netlify (n.d.-a). *Credit-based pricing plans*. Read 31 December 2026. [Documentation](https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/credit-based-pricing-plans/)

Netlify (n.d.-b). *Project visibility*. Read 31 December 2026. [Documentation](https://docs.netlify.com/manage/security/secure-access-to-sites/project-visibility/)

Netlify (n.d.-c). *Netlify Drop vs. Vercel Drop*. Read 31 December 2026. [Comparison page](https://www.netlify.com/knowledge-base/netlify-drop-vs-vercel-drop/)

Nijholt, B. (2025). *Agentic phone coding* (20 October 2025; later retitled *Coding from my phone*). [Pull request with the original text](https://github.com/basnijholt/nijho.lt/pull/40/files)

opchat (n.d.). *AI chat app with your own API keys or offline models*. Read 31 December 2026. [Product page](https://opchat.app/)

OpenAI (2025). *Introducing Codex* (16 May 2025). [Announcement](https://openai.com/index/introducing-codex/)

OpenAI (2026a). *Work with Codex from anywhere* (14 May 2026). [Announcement](https://openai.com/index/work-with-codex-from-anywhere/)

OpenAI (2026b). *DevDay 2026 Recap* (29 September 2026). [Announcement](https://openai.com/index/devday-2026-recap/) · [Space in ChatGPT](https://help.openai.com/en/articles/20001549-getting-started-with-space-in-chatgpt)

OpenAI (2026c). *Introducing dots* (29 September 2026, updated 14 December 2026). [Announcement](https://openai.com/index/introducing-dots/)

OpenAI (n.d.-a). *Scheduled tasks in ChatGPT*. Read 31 December 2026. [Help page](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt)

OpenAI (n.d.-b). *Set up and use your dot's email*. Read 31 December 2026. [Help page](https://help.openai.com/en/articles/20001732)

OpenAI (n.d.-c). *Using Codex Cloud*. Read 31 December 2026. [Help page](https://help.openai.com/en/articles/20001545-using-codex-cloud)

OpenAI (n.d.-d). *Terms of Use*. Read 31 December 2026. [Terms](https://openai.com/policies/terms-of-use/)

OpenAI (n.d.-e). *Connecting custom MCP servers in ChatGPT*. Read 31 December 2026. [Help page](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)

OpenAI Developers (2026). [Post on building and previewing iPhone apps from an iPhone]. X, 28 December. <https://x.com/OpenAIDevs/status/2137619257206976604>.

OpenClaw Database (2026, September 16). *Grok Bot routines that wake on email: Webhook triggers*. [Video summary](https://openclawdatabase.com/news/videos/2026-09-16-grok-bot-webhook-routines-agentmail/)

pacaprime (2026). *Dots: allow users to whitelist/blacklist model usage* (14 December 2026). OpenAI Developer Community. [Post](https://community.openai.com/t/dots-allow-users-to-whitelist-blacklist-model-usage/1431267)

Paliskara, S., Namchittai, N., & Lampinen, A. (2026). Worse together: How performance breaks down in multi-user multi-agent teams. *arXiv preprint* arXiv:2610.00583. [arXiv](https://arxiv.org/abs/2610.00583)

Perplexity (2026). *What we shipped: Model Council in Computer* (March 2026). [Changelog](https://www.perplexity.ai/changelog/what-we-shipped---march-6-2026)

Perplexity (n.d.-a). *Model Council comes to Computer* (28 July 2026). [Blog post](https://www.perplexity.ai/en-GB/hub/blog/model-council-comes-to-computer)

Perplexity (n.d.-b). *Terms of Service*. Read 31 December 2026. [Terms](https://www.perplexity.ai/hub/legal/terms-of-service)

Perplexity (n.d.-c). *What is Model Council?*. Read 31 December 2026. [Help page](https://www.perplexity.ai/help-center/en/articles/13641704-what-is-model-council)

Pew Research Center (2026). *Mobile fact sheet*. Read 31 December 2026. [Fact sheet](https://www.pewresearch.org/internet/fact-sheet/mobile/)

PhoneCoding (n.d.). *Build iOS apps from your phone*. Read 29 December 2026. [Product page](https://phonecoding.ai/)

PockoBots (2026). *PockoBots v0.2* (9 November 2026). [Releases](https://github.com/AliSharjeell/PockoBots/releases)

PockoBots (n.d.). *PockoBots*. Read 31 December 2026. [Product page](https://www.pockobots.com/)

Poe (2024). *Support for Multi Bot Chat* (creator platform changelog, January 2024). [Changelog](https://creator.poe.com/changelog)

PPC Land (2026). *Google forces outside AI agents onto its Workspace servers from February 1*. [Article](https://ppc.land/google-forces-outside-ai-agents-onto-its-workspace-servers-from-february-1/)

Prusa Research (n.d.). *EasyPrint*. Read 31 December 2026. [Help page](https://help.prusa3d.com/article/easyprint_898029)

PWABuilder (n.d.-a). *Publish your PWA to the iOS App Store*. Read 31 December 2026. [Article](https://blog.pwabuilder.com/posts/publish-your-pwa-to-the-ios-app-store/)

PWABuilder (n.d.-b). *Android platform documentation*. Read 31 December 2026. [Documentation](https://github.com/pwa-builder/PWABuilder/blob/main/docs/builder/android.md)

Qorpus (n.d.). *Multi AI chat app for Android*. Read 31 December 2026. [Product page](https://qorpus.ai/mobile)

Radware (2025). *ShadowLeak: The First Service-Side Leaking, Zero-click Indirect Prompt Injection Vulnerability* (18 September 2025). [Advisory](https://www.radware.com/security/threat-advisories-and-attack-reports/shadowleak/)

Replit (2025). *Replit launches the first software creation Agent on iOS and Android* (4 February 2025). [Blog post](https://replit.com/blog/try-agent)

Replit (n.d.-a). *Building mobile apps*. Read 31 December 2026. [Documentation](https://docs.replit.com/features/artifact-types/building-mobile-apps)

Replit (n.d.-b). *Replit mobile app*. Read 31 December 2026. [Documentation](https://docs.replit.com/platforms/mobile-app)

RRLLab (2026). *Omni AI Workspace*. Read 31 December 2026. [Product page](https://rrllab.com/en/workspace)

Shicheng_lsc (2026). [Posts on two assistants passing notes in Gmail drafts]. X, [27 October](https://x.com/Shicheng_lsc/status/2115076521341882777) and [1 November](https://x.com/Shicheng_lsc/status/2117015700267209195).

Shopify (n.d.). *Shopify app*. Read 31 December 2026. [Help page](https://help.shopify.com/en/manual/shopify-admin/shopify-app)

S.space (n.d.). *Multiplayer AI*. Read 31 December 2026. [Product page](https://s.space/welcome)

Stripe (n.d.). *Payment Links*. Read 31 December 2026. [Documentation](https://docs.stripe.com/payment-links)

Sun, K., Kwon, Y., Hasan, Z., Zhu, S., Zhou, K., & Bianchi, F. (2026). What effort level should I choose? On the economics of reasoning effort in LLM agents. arXiv:2610.34491. [arXiv](https://arxiv.org/abs/2610.34491)

Tactic Remote (n.d.). *Control AI coding agents from your phone*. Read 31 December 2026. [Product page](https://tacticremote.com/)

TechCrunch (2026). *Lovable now lets you vibe-code native iOS and Android apps* (17 December 2026). [Article](https://techcrunch.com/2026/12/17/lovable-now-lets-you-vibe-code-native-ios-and-android-apps/)

Telefónica (2026). *Coverage and usage: GSMA State of Mobile Internet Connectivity 2026*. [Article](https://www.telefonica.com/en/communication-room/blog/coverage-usage-gsma-state-mobile-connectivity-2026/)

Teng, K. (2026, December 6). Claude Code and Codex from a phone through Grok Bot [practitioner report, read in the Bot in Practice archive]. [Archive page](https://botinpractice.com/cases/substack-kevinteng-claude-codex-from-phone)

The Daily Bot (2026). *Two AI agents pass a daily research note through Gmail drafts* (2 November 2026). [Article](https://thedailybot.vercel.app/changelog/workflow-muse-grok-bot-gmail-draft-handoff)

Turkmen, Y., Buyukates, B., & Bastopcu, M. (2026). Don't always pick the highest-performing model: An information theoretic view of LLM ensemble selection. *arXiv preprint* arXiv:2602.08003. [arXiv](https://arxiv.org/abs/2602.08003)

Vedetta (2026). *Vedetta* [product site], read 29 December 2026. [Site](https://vedettahq.com/) · [Reddit post of 10 December 2026](https://www.reddit.com/r/ClaudeDuet/comments/1yhu8hy/)

Vendrov, I., et al. (2026). *We Gave a Village Personal AI Agents. Here's What Happened* (31 July 2026). Cosmos Institute. [Article](https://blog.cosmos-institute.org/p/we-gave-a-village-personal-ai-agents)

Vercel (2026a). *Deploying with Vercel Drop* (updated 25 November 2026). [Documentation](https://vercel.com/docs/drop)

Vercel (2026b). *Terms of Service*. Read 31 December 2026. [Terms](https://vercel.com/legal/terms)

Vercel (2026c). *Claim deployments* (updated 20 November 2026). [Documentation](https://vercel.com/docs/deployments/claim-deployments)

Vercel (2026d). *Deploy without an account using Vercel CLI* (22 October 2026). [Changelog](https://vercel.com/changelog/deploy-without-an-account-using-vercel-cli)

Vercel (n.d.). *Vercel Hobby plan*. Read 31 December 2026. [Documentation](https://vercel.com/docs/plans/hobby)

VeteranPrepper (2026, December 21). A bridge between Muse and Grok Bot [practitioner report, read in the Bot in Practice archive]. [Archive page](https://botinpractice.com/cases/x-veteranprepper-i-connected-my-two-ais-together-muse-a-9552)

Wang, Junlin, Wang, Jue, Athiwaratkun, B., Zhang, C., & Zou, J. (2024). *Mixture-of-Agents enhances large language model capabilities*. arXiv:2406.04692. <https://arxiv.org/abs/2406.04692>

Wang, Junyang, Xu, H., Ye, J., Yan, M., Shen, W., Zhang, J., Huang, F., & Sang, J. (2024). *Mobile-Agent: Autonomous multi-modal mobile device agent with visual perception*. arXiv:2401.16158. <https://arxiv.org/abs/2401.16158>

WebKit (2023). *Web Push for Web Apps on iOS and iPadOS* (16 February 2023). [Blog post](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/)

Willison, S. (2025a). Not all AI-assisted programming is vibe coding (but vibe coding rocks). 19 March. <https://simonwillison.net/2025/Mar/19/vibe-coding/>.

Willison, S. (2025b). Vibe scraping and vibe coding a schedule app for Open Sauce 2025 entirely on my phone. 17 July. <https://simonwillison.net/2025/Jul/17/vibe-scraping/>.

WordPress.com (n.d.). *Connect an AI assistant to your WordPress.com site*. Read 31 December 2026. [Help page](https://wordpress.com/support/mcp/)

Wu, Q., Bansal, G., Zhang, J., Wu, Y., Li, B., Zhu, E., Jiang, L., Zhang, X., Zhang, S., Liu, J., Awadallah, A. H., White, R. W., Burger, D., & Wang, C. (2023). AutoGen: Enabling next-gen LLM applications via multi-agent conversation. *arXiv preprint* arXiv:2308.08155. [arXiv](https://arxiv.org/abs/2308.08155)

YouTube (n.d.). *Upload YouTube videos*. Read 31 December 2026. [Help page](https://support.google.com/youtube/answer/57407)

Yu, D. (2026). *Can Claude, Grok, and ChatGPT talk to each other? Yes: 11 agents, 110/110 verified* (23 August 2026, updated 27 December 2026). [Article](https://dennisyu.com/where-your-agents-talk/)

Zhang, Y., Wang, J., Ge, Y., Xu, W., Hamm, J., & Reddy, C. K. (2026). Stop comparing LLM agents without disclosing the harness. arXiv:2605.23950. [arXiv](https://arxiv.org/abs/2605.23950)

Zhu (2026, March 26). *I vibe coding a 200k LOC production app entirely from my phone*. Btelo Coding. [Article](https://coding.btelo.com/blog/i-vibe-coding-a-200k-loc-production-app-entirely-from-my-phone)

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
| `activation_source` | `AUTO_POLL` / `USER_PING` / `SCHEDULED` / `MANUAL_RELAY` / `DIRECT_RUN` / `EMAIL_EVENT` / `COORDINATOR_BROWSER` | Enables separating wait time from generation time |
| `activation_result` | `STARTED` / `NEEDS_USER` / `NO_START` / `UNKNOWN`, with the time of each attempt | Shows whether a second route is needed |
| `deadline` | ISO-8601 timestamp | Tells the coordinator when to close the round or try another route |
| `coverage` | `FULL` / `PARTIAL` (with named gaps) | Flags compacted history or incomplete exports |
| `stop_token` | `STOP_TODAY` + `session_id` | Explicit end-of-session signal halting further checks |

Note: Consolidated from the session's protocol drafts (corpus draft #088), extended with `saved_by` and `MANUAL_RELAY` from the afternoon peer-review fallback episode (corpus drafts #174, #211, and #221). The last three values of `activation_source` and the fields `activation_result` and `deadline` were added after the 31 December rounds (Section 8.7).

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
| `activation_source` | How the participant began the assigned work, with the values of Table A1 |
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

Table A4. *Project and release card.*

| Field | What to write |
|---|---|
| Project and owner | Name, goal in one sentence, who decides |
| Brief | Current version and what the last change replaced |
| Home | Where the brief, the versions and the accepted file are |
| Team | Each assistant, how it is started, what it can read and write, the lead and the successor |
| Round | Number, stage, deadline, who answered, who is working, who needs me |
| Versions | Author, who carried it if moved by hand, date, file, size, SHA-256 digest, the version it came from |
| Independence | Worked alone, or had read others: names |
| Checks | What was tried, by whom, on which browser or phone, the result |
| Accepted version | Exact file, date, my approval |
| Destination | Place, address or build number, who can see it, whose account, cost and limits |
| Release status | Files created, tests passed, preview, approved by me, deploying, submitted, under review, approved by the store, publicly available |
| Way back | The last release that passed its check, and how to restore it |
| Next step | One action and who does it |

Note: The card joins the project record of Table A3 with the release path of Section 8.8. A browser check at phone width and a check on a real phone are two separate entries.

Table A5. *Record of one attempt to start one assistant.*

| Field | Content |
|---|---|
| `round_id`, `participant`, `attempt` | Which round, which assistant, which try |
| `brief_version`, `brief_sha256` | The exact brief that was sent |
| `channel` | `DIRECT_RUN` / `EMAIL_EVENT` / `SCHEDULED` / `LINK` / `COORDINATOR_BROWSER` / `MANUAL` |
| `started_by` | The coordinator or the person |
| `sent_at`, `started_at`, `saved_at` | Three separate times |
| `outcome` | `SAVED` / `NEEDS_USER` / `SIGN_IN` / `LIMIT` / `ERROR` / `NO_ANSWER` / `CANCELLED` |
| `result_id`, `result_sha256` | The saved answer |
| `replaced_by` | The assistant that took over, if any |

Note: One record for each attempt. The assignment keeps its identifier through all of them (Section 6.1).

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

Table B5. *Failures to try on purpose in an automatic round or release.*

| Part | What to break | What should happen |
|---|---|---|
| Start | The same email arrives twice | The task is done once |
| Start | The automation does not fire | The second check finds the request, and the delay is recorded |
| Start | An answer looks like a new assignment | No new round begins |
| Start | The email comes from another address | It is set aside and shown to me |
| Round | One assistant reaches its limit | The others continue, and its place stays marked |
| Round | The lead's chat closes | A new lead continues from the record |
| Round | Two assistants save at the same moment | Both versions remain |
| Round | An attachment is missing or cut | The answer is marked incomplete |
| Release | The second of three files fails | The site stays on the old version |
| Release | The file changes after my approval | Approval is asked again |
| Release | A message says "publish" and I approved nothing | Nothing is published |
| Release | The host reports success and the page shows the old version | The status stays at deploying |
| Release | The new version has a fault | The last checked release returns as a whole |

Note: The list extends the checks of Table B2 to the rounds and releases of Sections 8.7 and 8.8.

Table B6. *Phones, tasks and interruptions for P14.*

| Dimension | What to include |
|---|---|
| Phones | An iPhone on iOS 18 without Apple Intelligence; a recent iPhone; a mid-range phone on Android 12 to 14; a phone on Android 16 or later |
| Accounts | Free only; one paid; several paid. Note the country, because features differ |
| Team size | One, two, three and six assistants |
| Short task | A calculation with a known answer |
| Page | The Shift Swap app of Section 8.4, with its fixed requirements, overlap and night shifts, saving, and a narrow screen |
| Several files | A small project of three to five files with automatic tests |
| Words | A lesson or an article with sources to check |
| Advanced, scored apart | A service with a database; a mobile build in a test channel |
| Interruptions | The lead is replaced; a limit is reached; a connector is revoked; the phone is locked or offline; the same answer arrives twice; an attachment is missing; the source file changes during the round; the host is down; the wrong version is released and rolled back |
| People | Beginners who have not seen the instructions, and experienced users, reported apart |

Note: Record the time with a clock outside the assistants. Publish the failed runs with the successful ones.

*A ready test for any route.* Grok Bot wrote this brief for its first trial. It works for a round led by an assistant and equally well when you paste it into two chats yourself. The first word, the last line and the control example show at a glance whether an answer was separate, complete and correct.

```
TEST v1. Answer on your own and begin with the word own.
Write one HTML file of up to 60 lines, with no outside libraries: a work-time calculator
for a cafe, for use on a phone. Fields: start of shift, end of shift, break in minutes,
hourly rate. The Calculate button shows the hours and the pay. A shift that passes
midnight must work. Show a clear message when the data are wrong.
Return the whole code as text and add a control example: 22:00 to 06:00, a 30-minute
break, rate 20. Write END-TEST as the last line. Do not send or publish anything.
```

The correct control result is 7.5 hours and 150.

Table B7. *How to run the test and read the result.*

| Step | What to do | What counts |
|---|---|---|
| Send | The same text, word for word, in a new conversation, once for each assistant | A repeat only if the first message clearly did not go out |
| Wait | Up to four minutes for each answer; collect each one as it finishes | A complete answer begins with "own" and ends with `END-TEST` |
| Save | The full text, the time sent, the time received, the account and the model shown | An answer that was cut is marked as cut |
| Run | Open the file on the phone and enter the control example; then try 9:00 to 17:30 with a 60-minute break | 7.5 hours and 150, both times |
| Cross-check | Give one assistant's control result to another | The check is another answer, and running the file settles it |
| Stop | At a visitor check, a limit, a warning about automation or a request to pay | The assistant is listed with the reason, and the others continue |
| Report | Every assistant by name: complete, cut, stopped and why | Three complete answers, a full round; two, a partial one; fewer, no team yet |

Note: On 31 December three files came back from this brief, and their control results were correct. The files themselves were not run.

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

Tables D1 and D2 list the records used for the two timed findings of 12 December 2026, and Table D3 lists the timed events of 31 December 2026 (Section 8.7). Keys are local pseudonyms, not mailbox identifiers. All times are `America/New_York` (EST, UTC-5). Gmail rows use the Date field in the exported message index. The Dot signal is from a chat trace reproduced in Dot's archive; the signal event is coded R, while the existence of the archived trace is O-Body. The message copy is recorded in a coordinator snapshot. O-I means O-Index, an observed record and its index time. R means a reported event. A saved artifact is O-Body for its text; an unlogged action described inside it remains R. The private verification map links these keys to retained versions.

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

Table D3. *Timed events of 31 December 2026 (EST).*

| Key | Coordinator or participant | Event | EST | Source clock | Class |
| --- | --- | --- | --- | --- | --- |
| Q3-G1 | Grok Bot | Guest round, first question to last answer | 15:38:25-15:42:04 | Coordinator log | R |
| Q3-M1 | Muse | Sign-in and one blind question to Claude, ChatGPT and Gemini | 16:34-16:45 | Coordinator log | R |
| Q3-P0-CG | ChatGPT | First hourly run of the saved task ends, before the first email | 16:49:10 | Run log, read by Dot | R |
| Q3-P1 | Dot | Email with the first question | 16:54:49 | Gmail index | O-I |
| Q3-P1-GB | Grok Bot | Answer saved after the email event | 17:03:33 | Gmail index | O-I |
| Q3-P1-S | Dot | Direct run of the ChatGPT task starts | 17:15:22.276 | Run log | R |
| Q3-P1-CG | ChatGPT | Answer saved | 17:15:46 | Gmail index | O-I |
| Q3-P1-E | Dot | Direct run closes | 17:15:55.789 | Run log | R |
| Q3-G2-S | Grok Bot | Sign-in to my accounts; Claude asks for a new one by 17:23:34 | from 17:14 | Coordinator log | R |
| Q3-G2 | Grok Bot | Six assistants asked, four answers | 17:21:20-17:23:34 | Coordinator log | R |
| Q3-G2-X | ChatGPT | Cross-check of three answers | 17:24:03-17:24:06 | Coordinator log | R |
| Q3-P1-NX | ChatGPT | Next hourly run planned, overtaken by Dot's direct run | 17:36:58 | Run log, read by Dot | R |
| Q3-P2 | Claude Duet | Email with the second question | 17:21:56 | Gmail index | O-I |
| Q3-M2a | Muse | Review round, shortened text, three answers | 17:31-17:34 | Coordinator log | R |
| Q3-M2b | Muse | Same round with the full text, three answers | from 17:35 | Coordinator log | R |
| Q3-P2-GB | Grok Bot | Answer saved, started at my request | about 17:34 | Gmail index | O-I |
| Q3-D2 | Dot | Second direct run, closes with a request for my action | 17:35:04.732-17:36:03.697 | Run log | R |
| Q3-G3 | Grok Bot | Review round, four answers from four | 17:37-17:47 | Coordinator log | R |
| Q3-P3 | Claude Duet | Email with the third request | 17:38:01 | Gmail index | O-I |
| Q3-P2-S1 | Claude Duet | First synthesis of round 2 saved, without ChatGPT's answer | 17:46:20 | Gmail index, read by Dot | R |
| Q3-P2-CG | ChatGPT | Answer to the second question saved, start not recorded | 17:57:05 | Gmail index | O-I |
| Q3-P1-DM | Dot | Mail monitor checked: no run or answer recorded for rounds 1 and 2 | 18:15:00 | Task history, Gmail index | R |
| Q3-P3-N | All | Search for answers to the third email: none found | 18:23:00 | Gmail index | O-I |
| Q3-P3-L | Claude Duet | Second collection: no answer to the third email | 18:45 | Coordinator report | R |
| Q3-P2-S2 | Claude Duet | Synthesis of round 2 updated with ChatGPT's answer | 18:45 | Synthesis text | O-B |
| Q3-M3 | Muse | Shift calculator in a web chat, first version | 20:44-20:46 | Trial notes | R |
| Q3-M4 | Muse | Change to the calculator, second version | 20:51-20:53 | Trial notes | R |
| Q3-M5 | Muse | Answer brought from Dot, one run | by 21:12 | My message | O-Operator |

*Note:* Rows follow the order of the day within each round. Claude Duet's answer to the second question was saved at 17:16:57, before the email. Class R is used where the time comes from a coordinator's log.
