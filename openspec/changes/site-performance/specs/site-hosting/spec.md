# Spec Delta

## MODIFIED Requirements

### Requirement: Every address of the site requires sign-in
Every address that serves the site SHALL require sign-in through the site's Cloudflare Access application. This covers
the custom domain, `www`, the `pages.dev` production address and every preview deployment. No page, asset or search
index file SHALL be readable without a valid session.

#### Scenario: Opening a chapter without signing in
- **WHEN** a reader with no session opens a chapter or section URL on the custom domain
- **THEN** they see the login screen, not the page

#### Scenario: Bypassing the domain
- **WHEN** someone with no session opens the project's `pages.dev` address, a preview URL, or a search index file
  directly
- **THEN** they see the login screen, not the content

## REMOVED Requirements

### Requirement: Full-text search works on the hosted site
**Reason**: Search is replaced by an index split into small files, served with the pages. The `site-search`
capability now owns search, and no index file comes near the host's per-file limit.
**Migration**: The R2 bucket `tutorials-search`, its binding in `wrangler.toml` and the `search.json` Function are
removed. Search behaviour is specified in `site-search`.
