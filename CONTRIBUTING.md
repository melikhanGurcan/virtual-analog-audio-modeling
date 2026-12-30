# Reporting a correction

A useful report gives another reader a way to decide between two explanations. For a book correction, include the edition and a link to the precise section, equation, table or figure. The chapter’s **Cite this chapter** panel provides that link.

For an example, include the script name, revision, Python version, command, expected value with units, observed result and tolerance. Give the smallest synthetic input that reproduces it. Please omit recordings, private links, account data, third-party code and proprietary settings.

## Example of a useful check

In Chapter 3, does 997 Hz move the folded harmonic by 141 Hz or open a gap of 144 Hz? The 47th harmonic moves from 47,000 to 46,859 Hz. Its image moves up by 141 Hz while the input moves down by 3 Hz. Both numbers are correct for different comparisons. A proposed edit should say which quantity the reader is measuring.

## Proposing a change

- Keep one claim per change. Cite the source of any formula and state assumptions.
- Use only original contributions that you can share under the [applicable terms](THIRD_PARTY_NOTICES.md). Declare relevant AI assistance.
- Keep the scripts runnable offline with the Python standard library. Clear notebook outputs and local metadata.
- Add a check that would fail under the competing explanation. Run `python3 -B -m unittest discover -s tests -v` from the repository root.
- Include failed predictions and remaining limitations in your report.

A correction here applies to the companion. A change to the textbook also needs an entry in its editorial record.
