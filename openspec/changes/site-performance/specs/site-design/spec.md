# Spec Delta

## MODIFIED Requirements

### Requirement: Table of contents and search
Every chapter page and section page SHALL show an "On this page" table of contents on the right. It SHALL list the
page's headings at levels 2 and 3: the units of a section page, and the sections of a chapter page. The page title SHALL
NOT appear as an entry. The navbar SHALL offer the site search described by the `site-search` capability.

#### Scenario: Navigating a long chapter
- **WHEN** a reader opens a section page of the gauge theories chapter on a wide screen
- **THEN** an "On this page" list of the section's units is shown on the right and highlights the unit being read, and
  the navbar has a search box

#### Scenario: Title not repeated
- **WHEN** a reader opens a section page whose first unit has the same name as the section
- **THEN** that name appears once in the table of contents, as the unit, and the page title is not listed

## ADDED Requirements

### Requirement: Chapters expand to their sections in the sidebar
In a tutorial's sidebar, each written chapter SHALL be a collapsible entry whose title links to the chapter page and
which expands to the chapter's section pages in reading order. The chapter of the current page SHALL be expanded and
the others collapsed. Planned chapters SHALL stay single entries.

#### Scenario: Reader is in a section
- **WHEN** a reader views a section page of Fundamentals of Theoretical Physics
- **THEN** the sidebar shows the current chapter expanded to its sections with the current section marked, the other
  chapters collapsed, and the previous and next links lead to the neighbouring sections

#### Scenario: A planned chapter
- **WHEN** the sidebar lists a planned chapter
- **THEN** it is a single entry with its "planned" badge and nothing to expand
