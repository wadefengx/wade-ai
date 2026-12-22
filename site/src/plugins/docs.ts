import fs from "node:fs";
import path from "node:path";

export const REPO = "https://github.com/wadefengx/wade-ai";
export const ROOT = path.resolve(__dirname, "../../..");

// The site renders the repo's own Markdown in place; nothing is copied.
const ROOT_FILES = [
  "README.md",
  "AGENTS.md",
  "ROADMAP.md",
  "ponytail.md",
  "CHANGELOG.md",
  "QUICKSTART.md",
  "SECURITY.md",
  "README.en.md",
];
const DIRS = ["skills", "memory", "examples", "integrations", "templates"];
export const INCLUDE = [...ROOT_FILES, ...DIRS.map((d) => `${d}/**/*.md`)];

const isDoc = (rel: string) =>
  rel.endsWith(".md") && (ROOT_FILES.includes(rel) || DIRS.some((d) => rel.startsWith(`${d}/`)));

type Node = { type: string; url?: string; children?: Node[] };

// Relative links to files outside the site (scripts, eval results, archive) go to GitHub instead of breaking.
export function githubLinks() {
  return (tree: Node, file: { path: string }) => {
    const walk = (node: Node) => {
      if (
        (node.type === "link" || node.type === "definition") &&
        node.url &&
        !/^([a-z][\w+.-]*:|#|\/)/i.test(node.url)
      ) {
        const [target, hash] = node.url.split("#");
        const abs = path.resolve(path.dirname(file.path), decodeURIComponent(target));
        const rel = path.relative(ROOT, abs).split(path.sep).join("/");
        if (!isDoc(rel)) {
          const kind = fs.existsSync(abs) && fs.statSync(abs).isDirectory() ? "tree" : "blob";
          node.url = `${REPO}/${kind}/main/${rel}${hash ? `#${hash}` : ""}`;
        }
      }
      node.children?.forEach(walk);
    };
    walk(tree);
  };
}
