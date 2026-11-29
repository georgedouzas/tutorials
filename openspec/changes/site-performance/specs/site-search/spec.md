# Spec Delta

## Purpose

Full-text search across every tutorial from the navbar: an index split into fragments that the browser fetches on
demand, results that lead to the matching section heading, and the index served behind the site's sign-in.

## ADDED Requirements

### Requirement: Search from the navbar finds any word of the site
Every page SHALL offer a search box in the navbar that searches the text of every page of every tutorial. Each result
SHALL show the page title and an excerpt, and SHALL link to the heading nearest the match. Navigation, sidebars and
footers SHALL NOT be indexed.

#### Scenario: A term deep in a section
- **WHEN** a signed-in reader searches for a term that appears only in one exercise solution of one section
- **THEN** a result names that section's page and links to the heading of the unit that holds the exercise

#### Scenario: Sidebar text is not a hit
- **WHEN** a reader searches for a word that appears only in sidebar entries
- **THEN** no page is returned for that word

### Requirement: Search loads only what a query needs
The search index SHALL be split into files, none larger than the host's per-file limit. The browser SHALL download
only the parts a query needs, not the whole index. On a typical broadband connection, the first results SHALL appear
within one second of typing, after the first search of a visit.

#### Scenario: First search of a visit
- **WHEN** a reader opens the search and types a word
- **THEN** the browser fetches the search code and a small number of index fragments, not an index of the whole site,
  and results appear

#### Scenario: Index built at publish time
- **WHEN** the publish run builds the site
- **THEN** the search index is built from the rendered pages in the same run and uploaded with them, and no index file
  exceeds the per-file limit

### Requirement: The search index is behind the sign-in
The search code and index files SHALL be served from the same deployment as the pages, and so SHALL be protected by the
same sign-in.

#### Scenario: Fetching the index without a session
- **WHEN** someone with no session requests an index file directly
- **THEN** they get the login screen, not the file
