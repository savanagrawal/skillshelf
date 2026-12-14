# Security

## Reporting a vulnerability

Please report security issues privately, not in a public issue. Use GitHub's private
vulnerability reporting on this repository (the "Report a vulnerability" button under the
Security tab). That opens a private channel with the maintainer.

Tell us what you found, how to reproduce it, and what an attacker could do with it. You
will get an acknowledgement, and a fix or an explanation of why it is not treated as a
vulnerability.

## What counts here

skillshelf is a set of skill files plus small Python scripts (install, validate, routing).
The scripts use only the standard library and run on your own machine. Worth reporting:

- A script that could delete or overwrite files it should not (the install path is meant to
  be collision-safe and never touch skills it did not create).
- A path where `add` or `update` could run untrusted code while fetching an upstream skill.
- A bundled skill whose pinned content does not match its recorded hash, or whose licence or
  attribution is wrong.

## What does not apply

The skills themselves are instructions for an agent, not running services. A skill telling
an agent to do something risky in your own project is a content issue for an ordinary issue
or pull request, not a vulnerability report.
