# Evidence Handling

Store only sanitized evidence here.

Good evidence includes:

- cropped screenshots showing a rule ID, event time, and relevant fields;
- short redacted JSON alert excerpts;
- test output proving positive and negative fixtures;
- service-health and package-version summaries; and
- incident timelines without credentials or personal data.

Do not commit raw authentication logs, generated password archives, private
keys, session cookies, API tokens, or complete system exports.

Private working evidence belongs in `evidence/private/`, which is ignored by
Git.

