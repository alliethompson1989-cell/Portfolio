# Resilience assessment: verification notes

The assessment is an illustrative, client-side self-assessment, not a compliance certification. Its thresholds are proposed design requirements, not established regulatory standards.

## Decision: gates before aggregate maturity

A high score must not conceal an essential-service failure. A failed gate takes precedence over incomplete evidence, and unknown evidence is distinct from a confirmed zero maturity rating.

## Reproduce

From the repository root, using Node.js 22:

```sh
node --test tests/resilience.test.cjs
```

The tests exercise the scoring function from the actual HTML source. They cover complete evidence, critical failure, missing maturity evidence, unverified gates, and zero ratings. No production records or external services are required.

## Limitations

These are logic regression tests, not browser or accessibility tests. The test harness extracts the inline function from the HTML, so changes to script structure may require updating the harness. The tool does not validate the evidence submitted by a respondent. Browser interaction, keyboard navigation and screen-reader behavior require separate verification.
