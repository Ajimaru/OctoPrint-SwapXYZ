# Security Policy

## Supported versions

Security fixes are provided for the latest released version. Please make sure
you are running the most recent release before reporting an issue.

## Security model

How SwapXYZ affects the printer:

- **Jog commands only.** SwapXYZ rewrites the G-code of jog commands inside
  OctoPrint to swap or reverse axes. It opens no network connections, starts
  no daemon and stores no credentials.
- **Settings.** Its options are ordinary plugin settings, changed through
  OctoPrint's settings dialog.

## Reporting a vulnerability

**Please do not open a public GitHub issue for security vulnerabilities.**

Report it privately through GitHub's
[private vulnerability reporting](https://github.com/Ajimaru/OctoPrint-SwapXYZ/security/advisories/new)
or by email to **ajimaru_gdr [at] pm [dot] me**. Include:

- A description of the vulnerability and its potential impact.
- Steps to reproduce or a proof-of-concept (if safe to share).
- Any suggested mitigations you are aware of.

You will receive an acknowledgement of your report, followed by a status update
once it has been reviewed. If the issue is confirmed, a patch and coordinated
disclosure will follow as quickly as possible.

## Scope

Issues in scope for this project:

- G-code rewriting beyond the configured axis swap or reversal.
- Script injection through plugin settings or templates.

Out of scope:

- Vulnerabilities in OctoPrint itself — please report those to the
  [OctoPrint project](https://github.com/OctoPrint/OctoPrint/security).
- Vulnerabilities in a connector plugin (Serial, Moonraker, Bambu) — please
  report those to the respective project.
- Issues that require physical access to the OctoPrint host.
