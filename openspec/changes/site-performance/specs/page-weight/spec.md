# Spec Delta

## Purpose

Keeps every page of the site quick to open: a size limit for each rendered page, a check in the publish run that
enforces it, and caching of the shared assets that every page loads.

## ADDED Requirements

### Requirement: No rendered page is larger than 2 MB
Every HTML page of the rendered site SHALL be at most 2 MB, not counting the shared libraries, figures and search files
it loads. Pages are counted as served, before compression.

#### Scenario: The largest chapter after the split
- **WHEN** the site is rendered
- **THEN** every section page of Differential geometry is at most 2 MB

#### Scenario: A section grows past the limit
- **WHEN** a section page grows past 2 MB
- **THEN** the publish run fails, naming the page and its size, and nothing is deployed

### Requirement: Shared assets are cached by the browser
Shared libraries, stylesheets, fonts and search files SHALL be served with caching headers, so the browser does not
download them again for every page. HTML pages SHALL be revalidated, so readers see a new publication at once.

#### Scenario: Moving to the next section
- **WHEN** a reader moves from one section page to the next
- **THEN** the shared libraries come from the browser cache and only the new page's HTML and figures are downloaded

#### Scenario: After a publication
- **WHEN** a new version of a page is published and a reader reloads it
- **THEN** the reader sees the new version
