# Verification

## First publish (2026-11-29)

GitHub Actions run 46266315464 on `main` (commit 2694c02) succeeded in about 64 minutes:

- the render finished with no Quarto warnings; the log's only warnings are apt's CLI notice and the Jupyter kernel's
  TCP notice;
- **Move the search index out of the upload** passed: no file of `_site/` is above 25 MiB after `search.json` is
  moved out;
- **Upload the search index to R2** wrote `search/current.json` to `tutorials-search` ("Upload complete");
- **Deploy to Cloudflare Pages** uploaded 951 files; the deployment's own address was
  `https://1d046539.proofandcode.pages.dev`.

## 5.1 Every address requires sign-in

Checked with `curl` and no session, after the deploy. Every address returns `302` to
`https://proofandcode.cloudflareaccess.com/cdn-cgi/access/login/<host>` with a 143-byte body (the redirect only):

| Address | Result |
|---|---|
| `https://proofandcode.dev/` | login |
| `https://proofandcode.dev/complexity-science/networks/` (a chapter) | login |
| `https://proofandcode.dev/search.json` | login |
| `https://www.proofandcode.dev/` | login |
| `https://proofandcode.pages.dev/` | login |
| `https://proofandcode.pages.dev/search.json` | login |
| `https://1d046539.proofandcode.pages.dev/` (the deployment's preview address) | login |
| `https://1d046539.proofandcode.pages.dev/search.json` | login |

Before the first publish, a made-up preview host (`abc123.proofandcode.pages.dev`) also returned the login, and
`http://proofandcode.dev/` and `http://www.proofandcode.dev/` returned `301` to `https://`. The owner confirmed that
`www` forwards to `https://proofandcode.dev/` after sign-in.

## 5.2 Signing in

Before the first publish, the owner signed in with Google, GitHub and the one-time PIN, each with an address on
`tutorial-readers`, and all three reached the site. An address that was not on the list was refused (the Google and
GitHub accounts' own addresses, before they were added).

Still to record after the first publish: a chapter loads with its maths and figures, and a search for a term deep in
a long section (Differential geometry) returns that section.
