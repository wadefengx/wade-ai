import { useState } from "react";
import Link from "@docusaurus/Link";
import Layout from "@theme/Layout";
import Mermaid from "@theme/Mermaid";

import styles from "./index.module.css";

const INSTALL =
  "git clone https://github.com/wadefengx/wade-ai.git ~/ai-kb/wade-ai && python3 ~/ai-kb/wade-ai/scripts/wade.py install";

const PROMPT =
  "开工前读 https://github.com/wadefengx/wade-ai/blob/main/AGENTS.md ，再按本项目的约定和本轮任务执行。用实际的验证结果说明交付状态。";

const FLOW = `flowchart LR
  U["用户级指令文件"] -- 软链 --> A["AGENTS.md"]
  A --> R(("Agent"))
  S["skills/"] -. 用到时 .-> R
  B[".ai/CONTEXT.md"] <-- 认领、写回 --> R
  R --> G["git 提交"]`;

const PARTS = [
  {
    title: "AGENTS.md",
    body: "每次会话都加载的约定：哪些事直接做、哪些先问用户、验证到什么程度算交付。",
    to: "/docs/AGENTS",
  },
  {
    title: "Skills",
    body: "验证、调试、评审、接力、会话复盘等 9 个 skill，按描述自动加载，不占常驻上下文。也能作为插件装进 Copilot CLI、Codex 和 Claude Code。",
    to: "/docs/skills/verify/SKILL",
  },
  {
    title: "接力板",
    body: "一个 .ai/CONTEXT.md 加 git。Codex 做一半，Copilot 接着做，换哪个 harness 都能接上。",
    to: "/docs/skills/handoff/SKILL",
  },
  {
    title: "评估",
    body: "在临时仓库里调用真实的 harness，检查它是不是真的照规则做，结果都存档。",
    to: "/docs#评估",
  },
  {
    title: "SIM",
    body: "改规则前写下预期，改完回填实测。规则怎么来的、有没有用，都查得到。",
    to: "/docs/memory/sim",
  },
  {
    title: "路线图",
    body: "想清楚但还没做的改进，任何 Agent 都可以认领接着做。",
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
      <button type="button" className={styles.copy} onClick={copy} aria-label={label}>
        {copied ? "已复制" : "复制"}
      </button>
    </div>
  );
}

export default function Home() {
  return (
    <Layout description="和 AI Agent 协作开发的约定：AGENTS.md、Agent Skills、接力板和真实 harness 评估。">
      <main className={styles.page}>
        <section className={styles.hero}>
          <h1>让 AI Agent 按约定开工、接力和交付</h1>
          <p className={styles.lead}>
            一份 AGENTS.md、9 个按需加载的 skill、一块接力板，以及一套用真实 harness
            跑的评估。只依赖 Python 标准库和 Git。
          </p>
          <CopyPill text={INSTALL} label="复制安装命令" />
          <p className={styles.hint}>
            只要 skills？也可以<Link to="/docs#接入">作为插件安装</Link>。
          </p>
          <div className={styles.actions}>
            <Link className={styles.primary} to="/docs">
              读文档
            </Link>
            <Link className={styles.secondary} href="https://github.com/wadefengx/wade-ai">
              GitHub
            </Link>
          </div>
        </section>

        <section className={styles.split}>
          <div>
            <h2>接手前先核对</h2>
            <p>
              在代码目录运行 <code>wade.py start</code>
              。它只读本地信息：工作树、分支、完整提交号、有没有改动，以及接力板上有几项在进行、几项等用户决定。
            </p>
          </div>
          <div className={styles.terminal} aria-label="wade.py start 的输出示例">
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
          <h2>里面有什么</h2>
          <div className={styles.grid}>
            {PARTS.map((p) => (
              <Link key={p.title} to={p.to} className={styles.card}>
                <h3>{p.title}</h3>
                <p>{p.body}</p>
              </Link>
            ))}
          </div>
        </section>

        <section className={styles.section}>
          <h2>怎么生效</h2>
          <Mermaid value={FLOW} />
        </section>

        <section className={styles.dark}>
          <h2>不装也能用</h2>
          <p>一次性的任务，把这段直接发给 Agent：</p>
          <CopyPill text={PROMPT} label="复制提示词" />
        </section>
      </main>
    </Layout>
  );
}
