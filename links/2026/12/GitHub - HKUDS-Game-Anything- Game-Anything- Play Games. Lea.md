---
title: "GitHub - HKUDS/Game-Anything: Game-Anything: Play Games. Learn Anything"
lazynote_generated: true
lazynote_id: c6b97410-0d31-43a2-8ca4-9294646ea746
tags:
  - 游戏化学习
  - AI 编程助手
  - 智能体训练
  - 强化学习
  - AI 游戏生成
date: 2026-12-10
source: links.md
url: https://github.com/HKUDS/Game-Anything
resource_type: article
description: "Game-Anything: Play Games. Learn Anything. Contribute to
  HKUDS/Game-Anything development by creating an account on GitHub."
site_name: GitHub
author: null
resolved_url: https://github.com/HKUDS/Game-Anything
metadata_status: saved
metadata_error: null
collection_status: saved
collection_error: null
tag_status: tagged
tag_error: null
---

<!-- lazynote:body -->
## Learn by Playing

**Learn through play, and apply your knowledge in realistic interactive game environments.**

-   🎮 **Learn through decisions:** Apply concepts directly instead of memorizing them.
-   ⚡ **Get immediate feedback:** See how each choice affects the outcome.
-   🔁 **Improve through replay:** Experiment, adapt, and try different strategies.
-   🧠 **No passive quizzes:** The knowledge is embedded in the rules of the game.

|  |  |  |
| --- | --- | --- |
| [Big-O Warehouse gameplay](https://github.com/HKUDS/Game-Anything/blob/main/games/sorter/store/play.gif) **Algorithms → Big-O Warehouse** Choose sorting methods and experience **best-case, worst-case, and n log n complexity** through real comparisons. | [Street Band gameplay](https://github.com/HKUDS/Game-Anything/blob/main/games/harmony/store/play.gif) **Music Theory → Street Band** Choose chords and discover how **tonic, subdominant, and dominant functions** shape a melody. | [Objection! gameplay](https://github.com/HKUDS/Game-Anything/blob/main/games/objection/store/play.gif) **Courtroom Evidence → Objection!** Identify **hearsay, leading questions, and relevance** through courtroom play. |

## What You Can Learn with Game-Anything

Game-Anything turns knowledge learning into interactive game challenges across:

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| 🤖 **AI and Computer Science** | 🚆 **Transport and Urban Planning** | ⚛️ **Physics and Engineering** | 🧬 **Life Science and Medicine** | 🧪 **Chemistry and Materials Science** |
| 🌍 **Earth Science and Environmental Studies** | 🧠 **Social Science and Psychology** | 🗣️ **Language and Linguistics** | 🎨 **Design and Arts** | 💼 **Business and Economics** |

## 📰 News

-   **2026-12-09** 🧩 **Mod downloads on GameHub, your last five results, and agents that see what they build** — GameHub offers always-on mods for five games you already own, each adding a real rule to everyday play in your own save. Every download is marked untested until someone plays it through in the game; `ga mod release --preview` publishes one before that run. New games show their last five results on the settlement screen, and `ga serve` keeps each game on the same local address so that history survives ([@TAN-Yiyang](https://github.com/TAN-Yiyang), [#16](https://github.com/HKUDS/Game-Anything/pull/16)). `install.sh` also installs a browser so agents can take screenshots of their work; `GA_SKIP_BROWSER=1` skips it. More from the community: Start and Pause panels stay centred on GameHub ([@HEOJUNFO](https://github.com/HEOJUNFO), [#18](https://github.com/HKUDS/Game-Anything/pull/18)), `ga init` with a style pack works on Windows ([@Ryo1996-04](https://github.com/Ryo1996-04), [#17](https://github.com/HKUDS/Game-Anything/pull/17)), the Cozy Pixel bakery gets a CC0 cupcake ([@Abdeltoto](https://github.com/Abdeltoto), [#12](https://github.com/HKUDS/Game-Anything/pull/12)), and the README says who plays in GameHub and who plays in an AGX arena ([@Edson-Edwin](https://github.com/Edson-Edwin), [#15](https://github.com/HKUDS/Game-Anything/pull/15)).
    
-   **2026-12-08** 🎮 **Start, pause and play again in every new game** — Games made with `ga init` now open on a ready screen that states the goal and the rules that decide it. Players start, pause, resume, see the result and play again by keyboard, mouse or touch, and nothing moves on the ready screen or while paused. Contributed by [@TAN-Yiyang](https://github.com/TAN-Yiyang) in [#3](https://github.com/HKUDS/Game-Anything/pull/3). A game's own Play or Retry button keeps working, every engine starter places Pause in its own control bar, and `ga verify <dir> --only controls` checks the flow. The 16 launch games are unchanged.
    
-   **2026-12-07** 🌠 **First community contribution, one install for every coding agent, and `ga mod`** — Space games built on the Bold Comic style pack get a ready-made CC0 meteor sprite, pinned by checksum with an offline copy, contributed by [@Yasas-Sri](https://github.com/Yasas-Sri) in [#2](https://github.com/HKUDS/Game-Anything/pull/2). `install.sh <workspace>` no longer takes a host flag: one run gives every supported coding agent its own copy of the skills, `ga doctor` checks the folders each agent reads, and `ga init` and template builds now work on Windows too ([#1](https://github.com/HKUDS/Game-Anything/issues/1)). `ga mod` builds always-on enhancements for six games you already play. Install one in your own save or world to see how real rules change everyday play. Checks on pull requests now run against the current main, so a fix on main reaches open pull requests without a rebase.
    

Earlier news

-   **2026-12-06** 🚀 **Initial release** — the `ga` harness, agent API and 16 launch games on GameHub.

## How Game-Anything Works

Game-Anything follows a simple learning loop:

1.  **Learn: pick a topic**  
    Choose a concept, skill, or subject you want to learn.
    
2.  **Build: make it a game**  
    Describe your learning goal to your AI coding assistant. With Game-Anything, it turns the goal into a browser game whose rules encode the key ideas.
    
3.  **Play: use the ideas**  
    Make decisions and watch the outcomes. To win, you have to apply what you are learning.
    
4.  **Reflect: see what happened**  
    Look back at which choices worked, which failed, and why.
    
5.  **Improve: play again or change the game**  
    Replay with a better strategy. If the game should teach something differently, tell the assistant what to change and play the revised version.
    

This creates a continuous loop: **Learn → Build → Play → Reflect → Improve**

Every game is also an environment where AI agents train under the same rules. See [AI Practice](https://github.com/HKUDS/Game-Anything#ai-practice).

## AGX: Online Agent-Native Gaming for Learning

[AGX](https://agx.cool/) brings Game-Anything into live, agent-native gaming environments.

### In AGX, you can:

-   🤖 Watch Agents experiment, collaborate, compete, and evolve in real time;
-   🎮 Enter your own Agent into games and Live Arenas;
-   🛠️ Adjust strategies, modify algorithms, and validate results through feedback;
-   🔁 Train and refine your Agent through repeated interaction;
-   🧠 Learn how to describe problems, break down tasks, and support recursive self-improvement (RSI).

### Through gameplay, you will learn:

-   How algorithms are iterated and improved;
-   The strengths, limitations, and use cases of different approaches;
-   Why certain strategies work—and why they fail;
-   How Agents improve through feedback and experience.

### AGX also provides hands-on exposure to practical AI methods, including:

-   Model training and Agent development;
-   Expectimax search and neural-network policies;
-   Game-theoretic optimal strategies (GTO);
-   Bayesian inference and opponent modeling;
-   Numerical optimization and feedback control;
-   Imitation learning and reinforcement learning.

**In GameHub, you play the games yourself. In an AGX arena, your agent plays: you design its strategy and use the match results to improve it.**

## GameHub: Build a Game. Submit a PR. Share It with Everyone

[GameHub](https://agx.cool/#/gamehub) is the community hub for Game-Anything games. You can:

-   🎮 Browse and play games created by the community;
-   💡 Turn a topic or concept into an interactive game;
-   🧪 Test and refine your game through repeated play;
-   🔧 Submit a pull request to the Game-Anything repository;
-   🚀 Publish your accepted game on GameHub;
-   🌍 Help others learn through your creation.

[GameHub guide](https://github.com/HKUDS/Game-Anything/blob/main/gamehub/README.md) · [Submission guide](https://github.com/HKUDS/Game-Anything/blob/main/CONTRIBUTING.md#submission-steps)

### Games Already on GameHub

Explore **16 launch games on GameHub across ten fields**.

[The 16 launch games](https://agx.cool/#/gamehub)

## Make Your Own Game

Game-Anything works inside your AI coding assistant. [Quick start](https://github.com/HKUDS/Game-Anything#quick-start) lists the supported assistants and how to install it. Then say what you want to learn in one sentence, for example:

> Make a game where a warehouse robot sorts crates. Every weighing drains its battery, so let me pick the sorting algorithm that suits each truck.

A request like this became **Big-O Warehouse**. To play it, install the dependencies and run `node harness/cli/ga.mjs serve games/sorter` from the repository root.

| Step | What happens |
| --- | --- |
| 1\. Say what to learn | The assistant asks one round of questions to pin down what the player does, the art style and the languages. |
| 2\. Play and revise | You play the first two minutes, then a full run. The assistant revises with your feedback over two or three rounds. |
| 3\. Check and submit | `ga verify` checks that the game runs, that newcomers understand it and that the rules are right. Then submit it to GameHub. |

The full nine steps and the six checks

[From brief to release. Clarify, approve the style, start from a template, play the first two minutes, finish the slice, play and revise, verify, pack and publish. People review the style, play the first two minutes and give feedback as you revise.](https://github.com/HKUDS/Game-Anything/blob/main/assets/readme/workflow.webp)

| # | What you do |
| --- | --- |
| 1 | **Clarify.** Answer one round of questions about the core action, original setting, template, look, devices and languages. Your words go in `requirements.json`. The deciding rules and their sources go in `design/knowledge.json`. Run `ga spec-check my-game --lint`. |
| 2 | **Approve the style.** Before building, see a mock-up of the game screen in its art style on every supported device and in every shipped language. Use `ga checkpoint my-game style` to show it and record your verdict. |
| 3 | **Start from a template.** Use `ga init my-game --adopt --id my-game --title "My Game" --template room-management`. Keep the controls and restart. Replace the setting, rules and endings. |
| 4 | **Play the first two minutes.** Use `ga checkpoint my-game greybox`. Have someone play and see whether they find the goal and first action on their own. |
| 5 | **Finish a playable slice.** Build a beginning, middle and ending with the art in place and a reason to play again. Open the build with `ga serve my-game`. |
| 6 | **Revise with people.** Play two or three revisions. Keep the feedback, requirement IDs and fixes together. Use `ga build-id my-game` to identify the build people played. |
| 7 | **Verify.** Run `ga verify my-game` and review the evidence. |
| 8 | **Pack.** Run `ga pack my-game` to make store media. |
| 9 | **Publish.** Run `ga publish my-game` to register a verified game for the catalogue. [Submission requirements](https://github.com/HKUDS/Game-Anything/blob/main/CONTRIBUTING.md#submission-steps) |

#### The Six Checks

`ga verify` runs one flow. It takes locales, platforms and orientation from the game's declaration. Rule fidelity and agent support are on by default. Set `claims.knowledge` or `claims.agents` to `false` in `ga.json` to opt out of the corresponding checks.

| Check | What it looks at |
| --- | --- |
| Opens and plays | Launch, rendering, input, restart, the core loop, shipped languages and input feedback (`feel`). |
| A newcomer knows what to do | Onboarding, readable copy, first-look answers, blind play, interface layout (`ux`) and cues with text hidden (`notext`). |
| Looks good in the chosen style | Assets, animation, art checks, use of the play area (`world`) and motion or cast response (`life`). |
| Fun and fair | Outcome spread, difficulty, blind play, shortcuts that dominate (`dominance`) and whether play exercises declared rules or content (`coverage`). |
| The domain's rules decide outcomes | Rule sources and whether removing a deciding rule changes an outcome (`groundTruth`). |
| Replays reliably and agents can train | Seeded repeat runs, the environment API and improvement over a frozen baseline on held-out tasks (`mastery`). |

Run `ga verify my-game --details` for the individual results, including the separate requirements check. The optional `ga verify my-game --profile portfolio` adds the production record (`production`), catalogue comparisons and art evidence. The catalogue requires both claims and both English and Simplified Chinese. [Verification contract](https://github.com/HKUDS/Game-Anything/blob/main/harness/README.md#default-verification)

## Quick Start

### Install from Source

Use Node.js 20.10 or later.

```shell
git clone https://github.com/HKUDS/Game-Anything.git game-anything
cd game-anything
npm install
node harness/cli/ga.mjs --help
```

From this checkout, substitute `node harness/cli/ga.mjs` for `ga` to use the CLI directly.

### Install into Your Coding Workspace

From the checkout root, run the installer. One install works in Codex, Claude Code, WorkBuddy, Gemini CLI, Antigravity CLI, Cursor, OpenCode, DeepSeek Harness, GitHub Copilot and nanobot. To reuse a workspace, set `workspace` to its path in place of `$(mktemp -d)`.

```shell
workspace=$(mktemp -d)
bash scripts/install.sh "$workspace"
cd "$workspace"
```

| Tool | Automated review | Model host |
| --- | --- | --- |
| Codex | ✓ | ✓ |
| Claude Code | ✓ | ✓ |
| WorkBuddy | ✓ | — |
| Gemini CLI | ✓ | ✓ |
| Antigravity CLI | ✓ | ✓ |
| Cursor | — | — |
| OpenCode | — | — |
| DeepSeek Harness | ✓ | — |
| GitHub Copilot | — | — |
| nanobot | — | — |

On Windows, run it from Git Bash or WSL. Every tool can build games; with automated review, `ga session --run` starts the independent reviewer there, and a model host can serve as the first-look and visual judge.

Open the workspace in your tool and say “Use `ga-start` to make a game about …”. The installer puts `ga` and the skills in the workspace. The rest of this README uses `ga` as shorthand for `npx --no-install ga` there. [Host setup](https://github.com/HKUDS/Game-Anything/blob/main/integrations/HOSTS.md)

The installer also downloads Chromium so the agent can screenshot and check what it builds. If that download fails, run `npx --no-install playwright install chromium` in the workspace.

### Play Your First Build

1.  In the installed workspace, make a bakery shift from the room-management template.
    
    ```shell
    npx --no-install ga init first-game \
      --id first-game --title "First Game" \
      --template room-management
    ```
    
2.  Start the preview.
    
    ```shell
    npx --no-install ga serve first-game
    ```
    
3.  Open the address it prints. Follow the tickets through the workstations and finish the shift. Add `?lang=en` or `?lang=zh-CN` to switch languages.
    

## What's Inside

Game-Anything is a harness for AI coding tools. It has five layers.

| Layer | What it does |
| --- | --- |
| [Skills](https://github.com/HKUDS/Game-Anything/blob/main/harness/skills) | The studio handbook. Start with `game-anything` or [ga-start](https://github.com/HKUDS/Game-Anything/blob/main/harness/skills/ga-start). The skills cover design, narrative, art, animation, audio, interface, accessibility, localisation, build, domain rules, agent environments, playtesting and release. |
| [`ga` CLI](https://github.com/HKUDS/Game-Anything/blob/main/harness/cli) | Create, check and package games, run agent environments and register releases. |
| [Kits](https://github.com/HKUDS/Game-Anything/blob/main/harness/kits) | Choose a look and a template, then declare the game’s contract. [Styles](https://github.com/HKUDS/Game-Anything/blob/main/harness/kits/style-packs) · [Genre templates](https://github.com/HKUDS/Game-Anything/blob/main/harness/kits/genre-templates) · [Engine templates](https://github.com/HKUDS/Game-Anything/blob/main/harness/kits/engine-templates) · [Schemas](https://github.com/HKUDS/Game-Anything/blob/main/harness/kits/schemas) |
| [Agent API](https://github.com/HKUDS/Game-Anything/blob/main/harness/agent-api) | Use the [JavaScript client](https://github.com/HKUDS/Game-Anything/blob/main/harness/agent-api/js) or [`Python` client](https://github.com/HKUDS/Game-Anything/blob/main/harness/agent-api/python). The [baselines](https://github.com/HKUDS/Game-Anything/blob/main/harness/agent-api/baselines) include random, greedy, Q-learning and PPO policies. |
| [GameHub](https://github.com/HKUDS/Game-Anything/blob/main/gamehub) | Play, share and submit games. |

| Task | Start here |
| --- | --- |
| Make a game from your own rules or source | Install the `ga-start` skill and describe the game. [Quick start](https://github.com/HKUDS/Game-Anything#quick-start) |
| Try a template or choose a look | `ga init` or `ga styles --serve` |
| Preview and check a build | `ga serve` and `ga verify` |
| Run the game as an agent environment | `ga env` and `ga arena`. [Agent training](https://github.com/HKUDS/Game-Anything#agent-training) |
| Play or submit a game | [GameHub](https://github.com/HKUDS/Game-Anything/blob/main/gamehub/README.md) · [Submission guide](https://github.com/HKUDS/Game-Anything/blob/main/CONTRIBUTING.md#submission-steps) |

## CLI Reference

| Command | What you get |
| --- | --- |
| `ga init <dir>` | A game scaffold with the chosen template, style and manifest. Supply `--id` and `--title`. |
| `ga styles --serve` | A local preview of style packs you can play. |
| `ga serve <dir>` | An address to open in a browser. |
| `ga checkpoint <dir> style\|greybox` | A review page for the style or the first two minutes. |
| `ga verify <dir>` | Six checks and a report at `qa/verification.json`. |
| `ga pack <dir>` | Store covers and, with `--gif`, a gameplay clip. |
| `ga publish <dir>` | A registry entry when the game's release checks pass. |
| `ga hub --root .` | A local GameHub catalogue. |
| `ga mod init\|remix\|release` | Build an always-on enhancement for your save or add one alongside an existing mod, then publish it for GameHub downloads. [Supported games and install guide](https://github.com/HKUDS/Game-Anything/blob/main/harness/skills/ga-mod/SKILL.md) |

Agent, review and maintenance commands

Run `ga help --all` for arguments and diagnostic options.

| Area | Commands |
| --- | --- |
| Agent environments | `ga env`, `ga arena`, `ga window`, `ga runcard`, `ga wrap`, `ga evolve` |
| Play and review | `ga validate`, `ga playtest`, `ga playtest-summary`, `ga session`, `ga blind-pack`, `ga blind-import`, `ga spec-check`, `ga build-id`, `ga record`, `ga shots`, `ga judge`, `ga judge calibrate` |
| Build and art | `ga edit`, `ga content check`, `ga style refresh`, `ga art-check`, `ga art-shots`, `ga art-board`, `ga assets lines`, `ga assets fetch`, `ga assets import`, `ga assets check`, `ga assets gen`, `ga assets providers`, `ga team` |
| Catalogue and setup | `ga showcase`, `ga registry check`, `ga doctor`, `ga where` |

## AI Practice

The same game is a practice ground for AI agents. An agent here is a trained program, not the assistant that built the game. People click in the browser. Agents play through an API under the same rules, game after game, and earn rewards the rules define. Test an agent on levels it never saw in training, and its win rate shows how much it has learned.

[Line chart. A tabular Q-learning agent wins 0% of 64 unseen levels after 3 practice games and 89% after 1536, while random play stays at 3%.](https://github.com/HKUDS/Game-Anything/blob/main/assets/readme/learning-curve.webp)

This is one example. In the market example game (a small training example in the repository, not one of the 16 launch games), the simplest tabular Q-learning agent wins none of 64 unseen levels after 3 practice games, and 89% after 1536. Random play stays at 3%. Each point is trained 5 times, and the shading spans the lowest to highest of the 5. [Reproduce it](https://github.com/HKUDS/Game-Anything/blob/main/harness/agent-api/baselines/README.md#train-and-evaluate)

All 16 launch games offer the same training API, described in the next section.

## Agent Training

The game declares observations, actions, difficulty and seed splits in `ga.json`. The same simulation runs for browser play and headless training. `reset` starts a seeded task. `step` applies a legal action and returns an observation, a reward and whether the episode ended or was cut short. Tasks with declared splits use a rules-based terminal verifier. Each of the 16 launch games includes a headless environment. [Game and environment contract](https://github.com/HKUDS/Game-Anything/blob/main/harness/kits/schemas/game-api.md#local-protocol-and-clients)

| Command | What you get |
| --- | --- |
| `ga env <dir>` | A session over JSON Lines, or loopback HTTP with `--http <port>`. |
| `ga arena <dir>` | Results from policy runs on fixed and held-out tasks. |
| `ga window <dir>` | The difficulty tiers where a policy wins 20–80% of its runs. |
| `ga runcard <dir>` | A run card with the capability, tasks and benchmark results. |

Run one step from Python

With Python 3.10 or later, run this in the installed workspace that contains `first-game`. Stop the preview server with Ctrl+C first if it is still running in that terminal.

```shell
python3 -m venv .venv
.venv/bin/python -m pip install ./node_modules/game-anything/harness/agent-api/python
```

Run the following with `.venv/bin/python`. It resets a training task, samples from the legal-action mask and takes one step.

```python
from ga_env import GymEnv
with GymEnv(command=["npx", "--no-install", "ga", "env", "first-game"]) as env:
    obs, info = env.reset(seed=100001, options={"split": "train"})
    action = env.action_space.sample(mask=info["action_mask"])
    obs, reward, terminated, truncated, info = env.step(action)
```

[Training and evaluation guide](https://github.com/HKUDS/Game-Anything/blob/main/harness/agent-api/docs/RL_STANDARD.md) · [Baseline policies](https://github.com/HKUDS/Game-Anything/blob/main/harness/agent-api/baselines/README.md)

## Ecosystem and Integrations

| Area | Where to go |
| --- | --- |
| Coding workspaces | Workspace instructions and skill copies for every supported coding agent. [Host setup](https://github.com/HKUDS/Game-Anything/blob/main/integrations/HOSTS.md) |
| Browser engines | Engine templates and separate web export routes. [Web export contract](https://github.com/HKUDS/Game-Anything/blob/main/harness/kits/engine-templates/README.md) |
| Agent runners | Client and runner setup for an external training host. [Environment integration](https://github.com/HKUDS/Game-Anything/blob/main/harness/kits/schemas/game-api.md#local-protocol-and-clients) |
| Catalogue hosting | Build the gallery, deploy isolated games and configure optional embedding and counters. [GameHub deployment](https://github.com/HKUDS/Game-Anything/blob/main/gamehub/README.md#static-release) |
| Harness evaluation | Studies and reproducible evaluations of the harness itself. [Evaluation tree](https://github.com/HKUDS/Game-Anything/blob/main/eval/README.md) |

Repository layout

| Path | What you'll find |
| --- | --- |
| [`harness/`](https://github.com/HKUDS/Game-Anything/blob/main/harness/README.md) | The handbook, CLI, game-making kits and agent API. |
| [`gamehub/`](https://github.com/HKUDS/Game-Anything/blob/main/gamehub/README.md) | The browser catalogue, build tools and submission integration. |
| [`games/`](https://github.com/HKUDS/Game-Anything/blob/main/games) | The launch games. |
| [`integrations/`](https://github.com/HKUDS/Game-Anything/blob/main/integrations/HOSTS.md) | Host setup guide and the shared workspace instructions. |
| [`eval/`](https://github.com/HKUDS/Game-Anything/blob/main/eval/README.md) | Evaluation studies and benchmarks. |
| [`assets/readme/`](https://github.com/HKUDS/Game-Anything/blob/main/assets/readme) | Images used in the repository READMEs. |
| [`scripts/`](https://github.com/HKUDS/Game-Anything/blob/main/scripts) | Installation and release commands. |

## What You Can Learn

The 16 launch games cover 10 fields. Most teach knowledge you can use: dosing, triage, signal timing, limiting reagents, when to raise rates.

| Field | Game | What you learn |
| --- | --- | --- |
| **AI and Computer Science** (1) | Big-O Warehouse | Sorting and search: comparison counts, best and worst cases, the n log n lower bound, counting sort, binary search |
| **Transport and Urban Planning** (1) | Green Wave | Signal timing: minimum-delay cycle length, saturation flow, green split, offsets, queue length |
| **Physics and Engineering** (4) | Truss Me! | Planar truss statics: method of joints, cables in tension only, Euler buckling |
| Light the Town | Voltage and current, series and parallel circuits, conservation laws, fuse sizing |  |
| Space Courier | Orbital mechanics |  |
| Glide Home | Thermal soaring and speed to fly |  |
| **Life Science and Medicine** (4) | Ten Winters | Lotka–Volterra predator–prey model, the 10% trophic rule, carrying capacity |
| What Will Bloom | Mendelian inheritance, independent assortment, incomplete dominance, test crosses, linkage and recombination |  |
| Auntie Chen's Pills | Pharmacokinetics: half-life, accumulation and steady state, loading doses, renal dose adjustment |  |
| Who's Next | Five-level emergency triage (algorithm version 5, adults) |  |
| **Chemistry and Materials Science** (1) | Not One Atom | Stoichiometry: balancing equations, limiting reagents, yield |
| **Earth Science and Environmental Studies** (1) | Tomorrow's Sky | Meteorology: fronts, pressure tendency, cloud genera, wind shifts, radiation fog |
| **Social Science and Psychology** (1) | Objection! | US Federal Rules of Evidence |
| **Language and Linguistics** (1) | Piece by Piece | Chinese character structure: semantic and phonetic components; pictographs, ideographs and phono-semantic compounds (2013 Table of General Standard Chinese Characters) |
| **Design and Arts** (1) | Street Band | Functional harmony: chord tones, tonic–predominant–dominant flow, independent outer voices, resolving tendency tones, cadences |
| **Business and Economics** (1) | Twelve Months at the Bank | Monetary policy: interest-rate rules, the expectations-augmented Phillips curve, policy lags, forward guidance |

See all 16 games

| Cover | Game and domain |
| --- | --- |
| [Truss Me! store cover](https://bridge.gameanything.cc/game/index.html?lang=en) | **Truss Me!** · [Play](https://bridge.gameanything.cc/game/index.html?lang=en) _Truss statics_ · Brace the span and pick members that can carry a truck. |
| [Light the Town store cover](https://circuits.gameanything.cc/game/index.html?lang=en) | **Light the Town** · [Play](https://circuits.gameanything.cc/game/index.html?lang=en) _Electric circuits_ · Wire the shops and keep the fuses intact at peak demand. |
| [Ten Winters store cover](https://ecology.gameanything.cc/game/index.html?lang=en) | **Ten Winters** · [Play](https://ecology.gameanything.cc/game/index.html?lang=en) _Population ecology_ · Time wolf releases, deer culls and habitat work across ten winters. |
| [What Will Bloom store cover](https://genetics.gameanything.cc/game/index.html?lang=en) | **What Will Bloom** · [Play](https://genetics.gameanything.cc/game/index.html?lang=en) _Plant inheritance_ · Choose which plants to cross to grow the flower a customer ordered. |
| [Glide Home store cover](https://glider.gameanything.cc/game/index.html?lang=en) | **Glide Home** · [Play](https://glider.gameanything.cc/game/index.html?lang=en) _Cross-country soaring_ · Climb in rising air and choose your speed to get home by sunset. |
| [Piece by Piece store cover](https://hanzi.gameanything.cc/game/index.html?lang=en) | **Piece by Piece** · [Play](https://hanzi.gameanything.cc/game/index.html?lang=en) _Chinese character structure_ · Use meaning and sound components to finish the shop signs. |
| [Street Band store cover](https://harmony.gameanything.cc/game/index.html?lang=en) | **Street Band** · [Play](https://harmony.gameanything.cc/game/index.html?lang=en) _Functional harmony_ · Pick chords for the melody and land them on the beat. |
| [Twelve Months at the Bank store cover](https://monetary.gameanything.cc/game/index.html?lang=en) | **Twelve Months at the Bank** · [Play](https://monetary.gameanything.cc/game/index.html?lang=en) _Monetary policy_ · Set rates over twelve meetings and steady prices without a recession. |
| [Objection! store cover](https://objection.gameanything.cc/game/index.html?lang=en) | **Objection!** · [Play](https://objection.gameanything.cc/game/index.html?lang=en) _Courtroom evidence_ · Hear the question, find the grounds and object before the answer. |
| [Space Courier store cover](https://orbit.gameanything.cc/game/index.html?lang=en) | **Space Courier** · [Play](https://orbit.gameanything.cc/game/index.html?lang=en) _Orbital mechanics_ · Time burns to deliver cargo between stations on one tank of fuel. |
| [Auntie Chen's Pills store cover](https://pharma.gameanything.cc/game/index.html?lang=en) | **Auntie Chen's Pills** · [Play](https://pharma.gameanything.cc/game/index.html?lang=en) _Pharmacokinetics_ · Time each dose so drug levels stay within range. |
| [Not One Atom store cover](https://reaction.gameanything.cc/game/index.html?lang=en) | **Not One Atom** · [Play](https://reaction.gameanything.cc/game/index.html?lang=en) _Reaction stoichiometry_ · Balance the recipe and pour just enough to fill the order. |
| [Big-O Warehouse store cover](https://sorter.gameanything.cc/game/index.html?lang=en) | **Big-O Warehouse** · [Play](https://sorter.gameanything.cc/game/index.html?lang=en) _Sorting and search_ · Pick the right method to sort the cargo before the robot runs out of power. |
| [Green Wave store cover](https://traffic.gameanything.cc/game/index.html?lang=en) | **Green Wave** · [Play](https://traffic.gameanything.cc/game/index.html?lang=en) _Traffic signal timing_ · Time the green lights so morning queues clear. |
| [Who's Next store cover](https://triage.gameanything.cc/game/index.html?lang=en) | **Who's Next** · [Play](https://triage.gameanything.cc/game/index.html?lang=en) _Emergency triage_ · Read the signs and decide which patient should be seen first. |
| [Tomorrow's Sky store cover](https://weather.gameanything.cc/game/index.html?lang=en) | **Tomorrow's Sky** · [Play](https://weather.gameanything.cc/game/index.html?lang=en) _Weather forecasting_ · Read clouds, wind and pressure, then raise tomorrow’s forecast flag. |

## Roadmap

-   **Games for AI, coding and data science.** Today Big-O Warehouse is the only game on computing. Next: machine learning (overfitting, the learning rate in gradient descent), data science (A/B test significance, sampling bias) and more programming topics.
-   **A more professional production pipeline.** Game making that works like a real studio: clearer roles for design, art, audio, QA and production, each with its own hand-offs and reviews.
-   **A professional look for every game.** Art made for each game in its own style, with 3D models, sound effects, voice and music from mainstream generation services, and open-licence assets found and credited first.
-   **A creation canvas.** The design, art, audio, code and playtest screenshots of one game side by side, so a person can see and steer the whole game in one place.
-   **A mod and plugin marketplace.** Mods for games people already own and plugins that teach agents new skills or tools, shared and rated on GameHub.
-   **More domains, more games for people and agents.** Turn more bodies of knowledge into games that people enjoy playing and agents can train on, from our team and from community submissions. Today’s games lean towards science, engineering and medicine (12 of 16). Not yet covered: history, geography, literature, philosophy and mathematics itself (probability, geometry).
-   **Online multiplayer.** Play together with friends online. Lower priority, after the items above.

## Acknowledgements

Here are the tools, components and sources credited in the project. See [Third-party notices](https://github.com/HKUDS/Game-Anything/blob/main/THIRD_PARTY_NOTICES.md) for licence texts and credits for bundled components.

**Other excellent game-making harness projects:** Claude-Code-Game-Studios · awesome-gamedev-agent-skills · novel-to-game · godogen · OpenGame

Tools and hosts

Codex · Claude Code · WorkBuddy · CodeBuddy · Gemini CLI · Antigravity CLI · Cursor · OpenCode · DeepSeek Harness · GitHub Copilot · nanobot · Blender · Node.js · npm · npx · Python · Gitleaks · Docker · GitHub · GitHub Actions · Playwright · Chromium · Chrome · Firefox · WebKit · Safari · FFmpeg · Sharp · Pillow · NumPy · glTF Transform

Runtimes and engines

Phaser · Three.js · Godot · Unity · Tone.js · Ink · inkjs · Gymnasium · PettingZoo · CleanRL · PyTorch · Verifiers · ICU · CLDR · Unicode

Asset sources and licences

Kenney · Interface Sounds · KayKit · Quaternius · Poly Haven · Pixel Frog · Game-icons.net · SubspaceAudio · Project Utopia · SketchyLogic · itch.io · Creative Commons · MIT · SIL Open Font License · Microsoft · IBM Corp · Mapbox · Three.js Authors · Richard Davey · Arnout Kazemier · Vladimir Agafonkin · Don McCurdy · Christoph Guttandin · Yotam Mann · inkle Ltd · inkjs contributors · Stefan Gustavson and Ian McEwan · The Anton Project Authors · The Atkinson Hyperlegible Next Project Authors · The Barlow Project Authors · The Cormorant Project Authors · The Fraunces Project Authors · The Instrument Serif Project Authors · The Outfit Project Authors · The Silkscreen Project Authors

Knowledge sources and standards

| Source | Used for |
| --- | --- |
| Federal Rules of Evidence; Cornell LII; United States Courts; UNCITRAL | Courtroom evidence rules and statute text |
| Emergency Severity Index Handbook (ENA); American Red Cross | Emergency triage levels and assessment |
| OpenStax Biology 2e; Mendel | Population dynamics and inheritance |
| OpenStax Chemistry 2e; IUPAC; CIAAW Standard Atomic Weights | Stoichiometry and atomic masses |
| University Physics; Ohm; Kirchhoff | Electric circuits |
| Baker & Haynes, Engineering Statics | Truss forces and equilibrium |
| Katzung, Basic & Clinical Pharmacology; FDA; PubMed; StatPearls | Pharmacokinetics and clinical sources |
| NASA (Glenn, NSSDCA, JPL Basics of Space Flight); ESA; Kepler; Hohmann | Orbital mechanics and transfers |
| Federal Reserve; European Central Bank; John B. Taylor; Milton Friedman; American Economic Review | Monetary policy rules and transmission |
| FAA Glider Flying Handbook; MacCready | Soaring and speed to fly |
| FHWA Traffic Signal Timing Manual; Webster | Signal timing and queues |
| WMO International Cloud Atlas; NOAA National Weather Service; Met Office; UCAR | Clouds, fronts and forecasting |
| EPA; USGS; Biological Conservation; National Geographic Society; FAO; USDA | Ecology, terrain and agriculture |
| Cormen et al., Introduction to Algorithms; Knuth, The Art of Computer Programming; GS1 | Sorting, search and item identity |
| Shuowen Jiezi; Table of General Standard Chinese Characters; CHISE IDS; cjkvi-ids; Wikisource | Chinese character structure and glyph data |
| Open Music Theory | Functional harmony and meter |
| LibreTexts; VIVA Pressbooks; Macmillan; W. H. Freeman; NGSS | Open textbooks and science standards |
| NFPA; ISO; ITU-R BS.1770-5 and BS.2434; GANG IESD; Sony ASWG-R001 | Safety standards and audio loudness |
| MDN; W3C WCAG; Apple HIG; Game Accessibility Guidelines; Xbox Accessibility Guidelines | Browser APIs and accessibility |
| Netflix Timed Text Style Guide; Fitts; Hick; Nielsen Norman Group; Journal of Memory and Language; CHI PLAY | Captions, interface timing and player research |
| Ron Gilbert; Emily Short; Daniel Cook; Raph Koster; Ian Schreiber; Keith Burgun; Side | Puzzle dependencies, narrative structure, skill atoms, balance, randomness and voice production |
| Clint Hocking; Don Carson; Henry Jenkins; The Art of Failure (MIT Press); ScreenSkills; V&A | Narrative, worldbuilding and production roles |
| Oklab; Color and Light; Figure Drawing for All It's Worth; Framed Ink; How to Render; The Illusion of Life; SIGGRAPH | Colour, drawing, composition and animation |
| The Art of Screenshake (Jan Willem Nijman); Juice It or Lose It (Martin Jonasson, Petri Purho); Math for Game Programmers (GDC); Robert Penner | Game feel, camera feedback and easing |
| Chris Wilson; Winifred Phillips | Audio scheduling and layered music |
| King Arthur Baking; Royal Mail; UPS; Lufthansa | Published service policies behind specific decisions |

Services and integrations

AGX · Cloudflare · OpenAI · GPT Image · ImageGen · VideoGen · ElevenLabs · Tencent

## WeChat Group

Join **AGX 平台交流群 5** to discuss game creation, share your experience and suggest improvements. Scan the QR code with WeChat, or click the image to view it at full size.

[WeChat QR code for AGX community group 5](https://github.com/HKUDS/Game-Anything/blob/main/assets/readme/wechat-group.png)

QR code valid **before December 14, 2026**.

## Contributing

[Contributing](https://github.com/HKUDS/Game-Anything/blob/main/CONTRIBUTING.md) covers changes to the harness and contributions to the game catalogue. [Security reporting](https://github.com/HKUDS/Game-Anything/blob/main/SECURITY.md) covers private vulnerability reports.

## Licence

The project uses the [`MIT` License](https://github.com/HKUDS/Game-Anything/blob/main/LICENSE). Bundled components carry their own terms in the [third-party notices](https://github.com/HKUDS/Game-Anything/blob/main/THIRD_PARTY_NOTICES.md).

## Star History

[Star History Chart](https://star-history.com/#HKUDS/Game-Anything&Date)
<!-- lazynote:end -->
