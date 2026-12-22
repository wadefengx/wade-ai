import type { Config } from "@docusaurus/types";
import type * as Preset from "@docusaurus/preset-classic";
import { themes } from "prism-react-renderer";

import { INCLUDE, REPO, ROOT, githubLinks } from "./src/plugins/docs.ts";

const config: Config = {
  title: "wade-ai",
  tagline: "让 AI Agent 按约定开工、接力、验证和交付",
  favicon: "img/logo.svg",
  url: "https://wadefengx.github.io",
  baseUrl: "/wade-ai/",
  organizationName: "wadefengx",
  projectName: "wade-ai",
  trailingSlash: false,
  onBrokenLinks: "throw",
  onBrokenAnchors: "throw",
  i18n: { defaultLocale: "zh-Hans", locales: ["zh-Hans"] },
  markdown: {
    format: "detect",
    mermaid: true,
    hooks: { onBrokenMarkdownLinks: "throw" },
  },
  themes: ["@docusaurus/theme-mermaid"],
  presets: [
    [
      "classic",
      {
        docs: {
          path: ROOT,
          include: INCLUDE,
          sidebarPath: "./sidebars.ts",
          editUrl: ({ docPath }) => `${REPO}/edit/main/${docPath}`,
          beforeDefaultRemarkPlugins: [githubLinks],
          showLastUpdateTime: false,
        },
        blog: false,
        theme: { customCss: "./src/css/custom.css" },
      } satisfies Preset.Options,
    ],
  ],
  themeConfig: {
    colorMode: { respectPrefersColorScheme: true },
    navbar: {
      title: "wade-ai",
      logo: { alt: "wade-ai", src: "img/logo.svg", srcDark: "img/logo-dark.svg" },
      items: [
        { type: "docSidebar", sidebarId: "docs", label: "文档", position: "left" },
        { to: "/docs/QUICKSTART", label: "上手", position: "left" },
        { to: "/docs/ROADMAP", label: "路线图", position: "left" },
        { to: "/docs/README.en", label: "English", position: "right" },
        { href: REPO, label: "GitHub", position: "right" },
      ],
    },
    footer: {
      links: [
        { label: "AGENTS.md", to: "/docs/AGENTS" },
        { label: "Skills", to: "/docs/skills/verify/SKILL" },
        { label: "GitHub", href: REPO },
      ],
      copyright: "wade-ai · 文档直接渲染自仓库里的 Markdown",
    },
    prism: {
      theme: themes.github,
      darkTheme: themes.vsDark,
      additionalLanguages: ["bash", "powershell"],
    },
    mermaid: { theme: { light: "neutral", dark: "dark" } },
  } satisfies Preset.ThemeConfig,
};

export default config;
