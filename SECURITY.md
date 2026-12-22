# Security

Please do not describe a vulnerability in a public issue. Use **Report a vulnerability** in
the [Security tab](https://github.com/oyogi/clips/security). If the button is missing, open
an issue that only asks for a private contact. Fixes go into the latest version.

Never include OAuth files, tokens or the publishing database in a report.

The YouTube credentials are kept in `~/.local/state/youtube-clips/`, readable only by your
user and not encrypted. If they leak, revoke access in your
[Google account](https://myaccount.google.com/connections) and connect the channel again.
