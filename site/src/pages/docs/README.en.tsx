import { Redirect } from "@docusaurus/router";
import useBaseUrl from "@docusaurus/useBaseUrl";

// Preserve bookmarks to the original English summary.
export default function EnglishSummary() {
  return <Redirect to={useBaseUrl("/docs", { forcePrependBaseUrl: true })} />;
}
