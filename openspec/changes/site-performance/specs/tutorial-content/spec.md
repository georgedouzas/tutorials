# Spec Delta

## MODIFIED Requirements

### Requirement: Chapters are organised on two levels within a part

Within each part, chapters SHALL be thematic groups and their sections SHALL be the single-topic units of at most
six definitions. Each section, and the closing "Exercises" section, SHALL be its own page in the chapter's folder; the
chapter's page SHALL hold the title, the introduction and the linked list of its sections. Section identifiers SHALL
remain number-free slugs.

#### Scenario: A group chapter
- **WHEN** the reader opens the chapter "Sets, relations and topology"
- **THEN** its page shows the introduction and links to the section pages on sets and maps, relations and quotients,
  topological spaces, and compact and connected spaces, each with its own definitions, examples, exercises and figure

#### Scenario: Cross-references after regrouping
- **WHEN** chapters are regrouped or split into section pages
- **THEN** every existing cross-reference still resolves, and a reference to a block on another page links to it and
  names that page, as in "Theorem 3 of Metrics"

#### Scenario: Reading on
- **WHEN** a reader reaches the end of a section page
- **THEN** the next link leads to the chapter's next section, and after its last section to the chapter's "Exercises"
  page

### Requirement: Examples and exercises are folded under their statement
After each statement, its examples SHALL be grouped, with their connecting prose, in one collapsed box titled
**Examples** (green), and its exercises, with their prose and solutions, in one collapsed box titled **Exercises**
(violet). The integrative exercises on a chapter's exercises page SHALL be shown open, in a violet box with no fold,
each solution collapsed. In the PDF these boxes are printed expanded (design P1-P4).

#### Scenario: Reading the line of argument
- **WHEN** a reader opens a section page
- **THEN** the definitions and theorems are visible in their red-bordered boxes, and each is followed by a collapsed
  Examples box and a collapsed Exercises box

#### Scenario: A cross-reference into a folded box
- **WHEN** the text cites an example or exercise that is folded
- **THEN** the reference resolves to it

#### Scenario: The exercises page
- **WHEN** a reader opens a chapter's exercises page
- **THEN** every integrative exercise is visible at once, and each solution stays collapsed until it is opened

## ADDED Requirements

### Requirement: A section page starts at the section
A section page SHALL start with the section title, carrying the section's `sec-` label, and its units SHALL be its
top-level headings below that title.

#### Scenario: Opening a section page
- **WHEN** a reader opens the "Metrics" page of Differential geometry
- **THEN** the page title is "Metrics", `@sec-metrics` links to it, and its units are the page's top-level headings

### Requirement: Links written before the split keep working
A link to a label in the form `<chapter>/index.html#<label>`, written before chapters were split, SHALL lead to the
section page that now holds the label, at the label.

#### Scenario: An old link to a theorem
- **WHEN** a reader follows a link to a theorem's anchor on a chapter page
- **THEN** they land on the section page that holds the theorem, at the theorem

### Requirement: Chapters are written from the chapter, section and exercises templates
A new chapter SHALL be written as a chapter page from the chapter template, one page per section from the section
template, and its closing exercises page from the exercises template.

#### Scenario: Starting a chapter
- **WHEN** an author starts a chapter
- **THEN** they copy the chapter template to the chapter's `index.qmd`, the section template once per section, and
  the exercises template to `exercises.qmd`
