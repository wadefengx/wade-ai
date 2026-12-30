import { useState } from "react";
import { translate } from "@docusaurus/Translate";
import useDocusaurusContext from "@docusaurus/useDocusaurusContext";
import Link from "@docusaurus/Link";
import Layout from "@theme/Layout";
import Mermaid from "@theme/Mermaid";

import styles from "./index.module.css";

const INSTALL =
  "git clone https://github.com/wadefengx/wade-ai.git ~/ai-kb/wade-ai && python3 ~/ai-kb/wade-ai/scripts/wade.py install";

const PROMPT = translate({
  id: "home.prompt",
  message:
    "Read https://github.com/wadefengx/wade-ai/blob/main/en/AGENTS.md before you start. Follow this project’s instructions and my request. Tell me what you verified and what’s still untested.",
});

const FLOW = translate({
  id: "home.flow",
  message:
    'flowchart LR\n  U["User instructions"] -- symlink --> A["AGENTS.md"]\n  A --> R(("Agent"))\n  S["skills/"] -. on demand .-> R\n  B[".ai/CONTEXT.md"] <-- claim and update --> R\n  R --> G["Git commit"]',
});

const PARTS = [
  {
    title: "AGENTS.md",
    body: translate({
      id: "home.rules",
      message:
        "Set boundaries for every session. Decide what an agent can do on its own, when to ask and how to verify the work.",
    }),
    to: "/docs/AGENTS",
  },
  {
    title: "Skills",
    body: translate({
      id: "home.skills",
      message:
        "Nine skills cover debugging, review, testing and more. Load them as needed or install the plugin for Codex, Copilot CLI or Claude Code.",
    }),
    to: "/docs/skills/verify/SKILL",
  },
  {
    title: translate({ id: "home.boardTitle", message: "Relay board" }),
    body: translate({
      id: "home.board",
      message:
        "Start a task in Codex and finish it in Copilot. Git and a single .ai/CONTEXT.md file keep both agents up to date.",
    }),
    to: "/docs/skills/handoff/SKILL",
  },
  {
    title: translate({ id: "home.evalTitle", message: "Evaluations" }),
    body: translate({
      id: "home.eval",
      message:
        "Run real coding agents in disposable repositories. Check the files, commits and handoff notes they leave behind.",
    }),
    to: "/docs#evaluations",
    zhTo: "/docs#评估",
  },
  {
    title: "SIM",
    body: translate({
      id: "home.sim",
      message: "See why a rule changed, what the author expected and what the tests showed.",
    }),
    to: "/docs/memory/sim",
  },
  {
    title: translate({ id: "home.roadmapTitle", message: "Roadmap" }),
    body: translate({
      id: "home.roadmap",
      message:
        "Pick up a proposed improvement. Each entry explains the problem and how to tell when the work is done.",
    }),
    to: "/docs/ROADMAP",
  },
];

function CopyPill({ text, label }: { text: string; label: string }) {
  const [copied, setCopied] = useState(false);
  const copy = async () => {
    await navigator.clipboard.writeText(text);
    setCopied(true);
    setTimeout(() => setCopied(false), 1500);
  };
  return (
    <div className={styles.pill}>
      <code className={styles.pillText}>{text}</code>
      <button
        type="button"
        className={styles.copy}
        onClick={copy}
        aria-label={label}
        aria-live="polite"
      >
        {copied
          ? translate({ id: "home.copied", message: "Copied" })
          : translate({ id: "home.copy", message: "Copy" })}
      </button>
    </div>
  );
}

export default function Home() {
  const zh = useDocusaurusContext().i18n.currentLocale === "zh-Hans";
  return (
    <Layout
      description={translate({
        id: "home.description",
        message:
          "Share coding instructions across tools, hand off tasks with Git and test how agents follow your rules.",
      })}
    >
      <main className={styles.page}>
        <section className={styles.hero}>
          <h1>
            {translate({
              id: "home.title",
              message: "Switch coding agents without losing your place",
            })}
          </h1>
          <p className={styles.lead}>
            {translate({
              id: "home.lead",
              message:
                "Share one AGENTS.md, nine skills and a relay board across your tools. Test the rules with real agents. The core scripts need only Python and Git.",
            })}
          </p>
          <CopyPill
            text={INSTALL}
            label={translate({ id: "home.install", message: "Copy install command" })}
          />
          <p className={styles.hint}>
            {!zh && (
              <>
                The installer links the original Chinese rules.{" "}
                <Link to="/docs/AGENTS">Read them in English</Link>.<br />
              </>
            )}
            {translate({ id: "home.hint", message: "Just need the skills? " })}
            <Link to={zh ? "/docs#接入" : "/docs#install-only-the-skills"}>
              {translate({ id: "home.plugin", message: "Install the plugin" })}
            </Link>
          </p>
          <div className={styles.actions}>
            <Link className={styles.primary} to="/docs">
              {translate({ id: "home.read", message: "Read the docs" })}
            </Link>
            <Link className={styles.secondary} href="https://github.com/wadefengx/wade-ai">
              GitHub
            </Link>
          </div>
        </section>

        <section className={styles.split}>
          <div>
            <h2>{translate({ id: "home.start", message: "Check the workspace first" })}</h2>
            <p>
              {translate({ id: "home.run", message: "In your project, run " })}
              <code>wade.py start</code>
              {translate({
                id: "home.check",
                message:
                  ". It reads the local branch, full commit ID, working tree and relay board. You’ll see how many tasks are in progress and how many decisions are open.",
              })}
            </p>
          </div>
          <div
            className={styles.terminal}
            aria-label={translate({
              id: "home.output",
              message: "Sample output from wade.py start",
            })}
          >
            <div className={styles.lights}>
              <span />
              <span />
              <span />
            </div>
            <pre>
              <span className={styles.prompt}>$ python3 ~/ai-kb/wade-ai/scripts/wade.py start</span>
              {"\n"}root ~/work/site{"\n"}git feat/site-redesign a1b2c3d… clean{"\n"}board
              ~/work/site/.ai/CONTEXT.md{"\n"}todo 1 in progress, 0 open decisions
            </pre>
          </div>
        </section>

        <section className={styles.section}>
          <h2>{translate({ id: "home.contents", message: "What’s included" })}</h2>
          <div className={styles.grid}>
            {PARTS.map((p) => (
              <Link key={p.title} to={zh && p.zhTo ? p.zhTo : p.to} className={styles.card}>
                <h3>{p.title}</h3>
                <p>{p.body}</p>
              </Link>
            ))}
          </div>
        </section>

        <section className={styles.section}>
          <h2>{translate({ id: "home.how", message: "How it works" })}</h2>
          <Mermaid value={FLOW} />
        </section>

        <section className={styles.dark}>
          <h2>{translate({ id: "home.try", message: "Try it without installing" })}</h2>
          <p>
            {translate({
              id: "home.instruction",
              message: "For a one-off task, send your agent this prompt.",
            })}
          </p>
          <CopyPill
            text={PROMPT}
            label={translate({ id: "home.copyPrompt", message: "Copy prompt" })}
          />
        </section>
      </main>
    </Layout>
  );
}
