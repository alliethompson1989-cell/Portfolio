# Allie Rodrigues

**Technical Systems Analyst | Healthcare Technology | Software Quality | Data Investigation**

I investigate the problem behind the problem. My work spans healthcare SaaS, technical systems analysis, SQL-based data validation, integrations, quality assurance, and documentation.

I bring 10+ years in technology-focused roles and 20+ years of combined technology and operations experience. I enjoy making complex workflows understandable, tracing issues to the right layer, and turning findings into testable, actionable improvements.

**Portfolio website:** [alliethompson1989-cell.github.io/Portfolio](https://alliethompson1989-cell.github.io/Portfolio/)  
**LinkedIn:** [allie-rodrigues](https://www.linkedin.com/in/allie-rodrigues)  
**Email:** [rodrigues.e.allie@gmail.com](mailto:rodrigues.e.allie@gmail.com)

[![Portfolio validation](https://github.com/alliethompson1989-cell/Portfolio/actions/workflows/validate-portfolio.yml/badge.svg)](https://github.com/alliethompson1989-cell/Portfolio/actions/workflows/validate-portfolio.yml)

## Selected work

| Sample | Focus | Included |
| --- | --- | --- |
| [IAM automation lab](projects/iam-automation/) | PowerShell, Python, identity lifecycle, access auditing | Synthetic records, review-only action plans, unit tests |
| [Ticket trend review](projects/ticket-trend-analysis/) | Python, pattern analysis, issue aging | Reproducible script, sample data, unit tests |
| [SQL data validation](projects/sql-validation/) | SQLite, referential integrity, integration status | Schema, seed data, checks, runner |
| [Appointment rescheduling QA](projects/qa-test-plan/) | Functional QA, regression, authorization, accessibility | Test matrix, acceptance criteria, defect report |
| [Cyber resilience framework](projects/cyber-resilience/) | Operational independence, recovery governance | Proposed framework, fictional healthcare case |
| [AI response quality evaluation](projects/ai-response-quality/) | AI QA, factual grounding, regression | Synthetic cases, rubric, defect report |

These are self-contained technical demonstrations built around fictional systems and synthetic data. They illustrate my approach, not confidential client work or production deliverables.

Try the [interactive resilience assessment](https://alliethompson1989-cell.github.io/Portfolio/resilience-assessment.html).

## How I work

- **Investigate:** Look at records, configuration, permissions, user workflows, and integrations before settling on a root cause.
- **Validate:** Define expected behavior, build repeatable checks, and separate evidence from assumptions.
- **Communicate:** Write clear issue reports and documentation that teams can actually use.
- **Improve:** Look for recurring patterns that suggest a systemic fix, better testing, or clearer processes.

## Explore

Open [index.html](index.html) to see the portfolio website locally, or [samples.html](samples.html) for the technical examples. The site is static HTML/CSS with no build process or external dependencies.

## Reproduce the checks

From the repository root, with Python 3.12 and Node.js 22:

```sh
python -m unittest discover -s projects/ticket-trend-analysis -p 'test*.py'
python -m unittest discover -s tests -p 'test*.py'
node --test tests/resilience.test.cjs
```

The regression checks cover malformed ticket data, duplicate identifiers, configurable aging thresholds, SQL NULL handling and resilience gate precedence. [Continuous integration results](https://github.com/alliethompson1989-cell/Portfolio/actions) are available for inspection.

[Resilience design and testing notes](docs/resilience-testing.md) explain the scoring decisions and limitations. These checks do not establish production readiness or accessibility conformance.

## Background

My experience includes TheraDriver/Basil Therapy, Accenture, Hims & Hers, Western Governors University, and Brigham Young University. My work has included healthcare application investigation, release validation, Jira defect tracking, SQL and Metabase analysis, regression testing, accessibility reviews, knowledge resources, and technical training documentation.
