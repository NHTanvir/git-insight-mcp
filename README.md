# git-insight-mcp: explore git history from your AI assistant

**git-insight-mcp is an MCP server that lets Claude, Cursor and other AI assistants answer questions about a local git repository: who changed what, which files change most, and how branches differ.**

```bash
pip install git+https://github.com/NHTanvir/git-insight-mcp
claude mcp add git-insight -- git-insight-mcp
```

Then ask: *"Which files in ./my-project change most often, and who works on them?"*

No dependencies, no API key, Python 3.10 or later. Works with Claude Code, Claude Desktop, Cursor and any other MCP client that runs stdio servers.

## Tools

| Tool | What it does |
|---|---|
| `repo_summary` | Summarize a repository: branch, commits, files and activity dates. |
| `recent_commits` | List recent commits, optionally by one author. |
| `search_commits` | Find commits whose message contains a text, ignoring case. |
| `file_history` | List the commits that changed a file, following renames. |
| `change_hotspots` | Rank the files changed most often in the last 1000 commits. |
| `contributors` | List contributors with their commit counts. |
| `compare_branches` | Compare two branches: commits on each side and changed files. |
| `stale_branches` | List local branches with no commit for a number of days. |

## Other MCP clients

```json
{ "mcpServers": { "git-insight": { "command": "git-insight-mcp" } } }
```

## FAQ

### Does it change anything?

No. It only runs git commands that read, and it never contacts a remote.

### What are its limits?

History tools return at most 200 commits, and `change_hotspots` looks at the last 1000. It needs `git` installed. Use it on repositories you trust, because git reads each repository's own configuration.

## Develop

```bash
python -m unittest discover -s tests
```

MIT licensed. Early release (0.1.0): bug reports are welcome.
