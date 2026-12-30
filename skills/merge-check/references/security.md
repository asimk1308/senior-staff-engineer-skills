# Security checks before release

Use only the parts that fit this change.

**Security:** what can an attacker, or the wrong tenant, do after this ships that they couldn't before?
- **New ways in:** endpoint, topic, webhook, upload, job or admin page. Trace the server-side check in the gateway or security config and the code. Hidden in the UI or behind a flag isn't protection.
- **Tenant scope:** the tenant comes from the verified identity, never from an ID, header or body the caller can change.
- **Loosened rules:** open or anonymous routes, CORS, TLS checks, cookies, tokens, roles, cloud or network rules, debug or admin endpoints. Each needs a reason. Compare production config, not only dev.
- **Secrets** in code, config, tests, logs or history: replace them, deleting the line isn't enough. New ones must be in production's store before the deploy.
- **Dependencies and build:** expected source, pinned version, known serious vulnerabilities, released only days ago? Use scan results, or say it wasn't scanned.
- **Untrusted input** reaching SQL, a shell, a file path, a template, deserialisation or an outgoing URL (block internal addresses, also after redirects).
- **Data leaving:** personal data or tokens in responses, logs, events or a third party.
- **Access check down:** is access refused?
- **AI agents and MCP servers:** new tools or wider scopes, untrusted text that can trigger a tool, tokens or custom headers passed through or sent to the wrong server, tool definitions changed since approval, internal URLs reached during discovery.
- **Undo:** does it reopen an old hole, or leave keys and permissions behind?

Suggest a security review for new login or access logic, encryption, payments, or anything newly open to the internet.
