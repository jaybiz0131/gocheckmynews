# gocheckmynews.com retirement report

Merge commit: bce2366 (main), from branch claude/retire-news. Date: 2026-12-02.

## Result
- Addresses listed: 2185 (docs/RETIRE-ADDRESSES.txt). Built from the production sitemap (49 priority pages), the full built output (574 articles plus home, section, coverage, edition and policy pages) and the existing generated _redirects (superseded-article sources).
- Addresses redirected: 2185, each a forced 301 (301!) to https://gocheckmy.com/, plus the catch-all.
- Could not be mapped: none. Every address, the home and the catch-all go to https://gocheckmy.com/.
- Proof: pre-merge against the local Netlify CLI dev server (no deploy preview exists without a pull request) and post-merge against production, both in docs/RETIRE-PROOF.txt. Every address answers 301 in one hop to https://gocheckmy.com/, which answers 200. Nothing under /archive/ is served (probes redirect). /robots.txt answers 200 and names no sitemap.

## Choices to know about
- The catch-all is a plain (not forced) 301 so that public/robots.txt is still served. A forced catch-all would redirect robots.txt too. All 2185 listed addresses are forced.
- Source moved to archive/ (not served, history untouched). The workflows stay in .github/workflows; they point at scripts that now live in archive/, so a manual dispatch would fail. They are retired.

## Workflows
No workflow had a live schedule or push trigger left: the N-1 change of 2026-11-22 had already removed them. Checked all seven: gdelt-probe, janitor, news-aging, news-brief, publicist, verify-news-pipeline, watcher. Each keeps workflow_dispatch only (news-brief also keeps workflow_call). No schedule removed in this change.

## Search Console
None for this site.

## Untouched
The Netlify site stays deployed (it serves the redirects) and the domain stays registered.
