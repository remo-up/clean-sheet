# Clean Sheet · CSV quality gate

Check a contact export before importing it into a CRM. Python 3.10+, standard library only.

    python3 audit.py sample.csv
    python3 -m unittest -v

The sample flags record 2 as a duplicate and record 3 for two missing or invalid fields. The final JSON line reports **3 rows, 2 flagged, 1 clean**.

Use the exit code in an import pipeline: 0 clean, 1 flagged, 2 input error. The source is never rewritten. Reports use record numbers, not cell values. Input must include unique headers and lowercase name and email columns.

Rows stream through the reader. Memory grows with distinct email addresses. Email comparisons ignore case and surrounding whitespace. This checks format, not mailbox deliverability.
