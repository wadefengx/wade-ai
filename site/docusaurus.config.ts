import type { Config } from "@docusaurus/types";
import type * as Preset from "@docusaurus/preset-classic";
import { themes } from "prism-react-renderer";

import { REPO } from "./src/plugins/docs.ts";

const config: Config = {
  title: "wade-ai",
  tagline: "Shared instructions, handoffs and checks for coding agents",
  favicon: "img/logo.svg",
  url: "https://wadefengx.github.io",
  baseUrl: "/wade-ai/",
  organizationName: "wadefengx",
  projectName: "wade-ai",
  trailingSlash: false,
  onBrokenLinks: "throw",
  onBrokenAnchors: "throw",
  i18n: {
    defaultLocale: "en",
    locales: ["en", "zh-Hans"],
    localeConfigs: { en: { label: "English" }, "zh-Hans": { label: "简体中文" } },
  },
  markdown: {
    format: "detect",
    mermaid: true,
    hooks: { onBrokenMarkdownLinks: "throw" },
  },
  themes: ["@docusaurus/theme-mermaid"],
  presets: ["./src/plugins/docs.ts"],
  themeConfig: {
    colorMode: { respectPrefersColorScheme: true },
    navbar: {
      title: "wade-ai",
      logo: { alt: "wade-ai", src: "img/logo.svg", srcDark: "img/logo-dark.svg" },
      items: [
        { type: "docSidebar", sidebarId: "docs", label: "Docs", position: "left" },
        { to: "/docs/QUICKSTART", label: "Quick start", position: "left" },
        { to: "/docs/ROADMAP", label: "Roadmap", position: "left" },
        { type: "localeDropdown", position: "right" },
        { href: REPO, label: "GitHub", position: "right" },
      ],
    },
    footer: {
      links: [
        { label: "AGENTS.md", to: "/docs/AGENTS" },
        { label: "Skills", to: "/docs/skills/verify/SKILL" },
        { label: "GitHub", href: REPO },
      ],
      copyright: "wade-ai · Built from the Markdown files in this repository",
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
