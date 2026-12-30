import fs from "node:fs";
import path from "node:path";

import classic from "@docusaurus/preset-classic";
import type { LoadContext } from "@docusaurus/types";

export const REPO = "https://github.com/wadefengx/wade-ai";
const ROOT = path.resolve(__dirname, "../../..");

// The site renders the repo's own Markdown in place; nothing is copied.
const ROOT_FILES = [
  "README.md",
  "AGENTS.md",
  "ROADMAP.md",
  "ponytail.md",
  "CHANGELOG.md",
  "QUICKSTART.md",
  "SECURITY.md",
];
const DIRS = ["skills", "memory", "examples", "integrations", "templates"];
const INCLUDE = [...ROOT_FILES, ...DIRS.map((d) => `${d}/**/*.md`)];

const isDoc = (rel: string) =>
  rel.endsWith(".md") && (ROOT_FILES.includes(rel) || DIRS.some((d) => rel.startsWith(`${d}/`)));

type Node = { type: string; value?: string; url?: string; children?: Node[] };

// Relative links to files outside the site (scripts, eval results, archive) go to GitHub instead of breaking.
function githubLinks({ source }: { source: string }) {
  return (tree: Node, file: { path: string }) => {
    // Only GitHub needs the English introduction before the Chinese README.
    if (file.path === path.join(ROOT, "README.md") && tree.children) {
      const start = tree.children.findIndex(
        (n) => n.type === "heading" && n.children?.[0]?.value === "简体中文",
      );
      if (start >= 0) tree.children.splice(1, start);
    }
    const walk = (node: Node) => {
      if (
        (node.type === "link" || node.type === "definition") &&
        node.url &&
        !/^([a-z][\w+.-]*:|#|\/)/i.test(node.url)
      ) {
        const [target, hash] = node.url.split("#");
        const abs = path.resolve(path.dirname(file.path), decodeURIComponent(target));
        const rel = path.relative(ROOT, abs).split(path.sep).join("/");
        if (!isDoc(path.relative(source, abs).split(path.sep).join("/"))) {
          const kind = fs.existsSync(abs) && fs.statSync(abs).isDirectory() ? "tree" : "blob";
          node.url = `${REPO}/${kind}/main/${rel}${hash ? `#${hash}` : ""}`;
        }
      }
      node.children?.forEach(walk);
    };
    walk(tree);
  };
}

// Keep the same document IDs in both locales so the language menu stays on the current page.
export default function docsPreset(context: LoadContext) {
  const prefix = context.i18n.currentLocale === "en" ? "en/" : "";
  const source = path.join(ROOT, prefix);
  return classic(context, {
    docs: {
      path: source,
      include: INCLUDE,
      sidebarPath: "./sidebars.ts",
      editUrl: ({ docPath }) => `${REPO}/edit/main/${prefix}${docPath}`,
      beforeDefaultRemarkPlugins: [[githubLinks, { source }]],
      showLastUpdateTime: false,
    },
    blog: false,
    theme: { customCss: "./src/css/custom.css" },
  });
}
