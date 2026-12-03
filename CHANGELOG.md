# Changelog

## 0.1.0 — 2026-12-03

- Introduce the stdio MCP door with header-only mailbox checking, individual letter reading, a letter resource, and CLI-backed send, reply and file tools.
- Require a pinned CLI and registered identity; confine replies to the intended participant and inbox, and keep relay correspondence with its bridge. Handle repeated acknowledgements using the durable reply.
- Validate letter identifiers, timestamps, metadata and resource URIs; reject unsafe or duplicate frontmatter, avoid echoing unvalidated input, and bound copied threads. Preserve letter types and support LF and CRLF frontmatter.
- Make server-authored text the result contract and report doorbell outcomes separately from durable writes. Support the public Letterbox environment variables with a warning for legacy bus names.
- Document the public CLI setup, five tools, safety practices and pull-only MCP host; exercise mutations against the public CLI.
- Add a pinned, non-root container image and bind-mount guidance for a mailbox and CLI installation. Container builds and operation depend on a running Docker daemon and compatible helper.
