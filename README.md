# IssueFlow MCP server

[IssueFlow](https://www.issueflow.cloud) runs your GitHub issues through a delivery workflow you design: triage, design, implementation, review and merge. Each stage is handled by the AI coding agents you already use, and a person approves wherever you choose.

The IssueFlow MCP server lets GitHub Copilot, VS Code, Claude, ChatGPT and other MCP clients work with that workflow. You can ask what's running, see what's waiting on you, find out why an issue is held, and answer gates and agents' questions without leaving your editor or chat.

```
https://api.issueflow.cloud/mcp
```

It is a hosted remote server, using streamable HTTP and OAuth 2.1 sign-in with GitHub. There is nothing to install or run locally. This repository holds the README, the registry listing and the client plugins. The server itself runs at the URL above.

## What it can do

| Area | Examples |
|---|---|
| **Board** | What's running, what's waiting on a person, a short board digest, open pull requests, finished issues |
| **Issues** | Why an issue is held, its stage history, admit, pause, resume, retry or restage an issue, set dependencies |
| **Gates and questions** | Approve or reject a human gate, answer an agent's question, escalate for a decision |
| **Configuration** | Read and validate a solution's workflow configuration, look up config keys, start from templates |
| **Learning and optimization** | Review the lessons agents learned, and approve or reject workflow improvement proposals |
| **Workers and scheduled agents** | See worker health, drain a worker, run a scheduled agent now |
| **Documentation** | Read IssueFlow's guides and docs |

Every tool has a title and is marked read-only or as one that makes changes, so your client can ask you before acting. What you can see and change follows your IssueFlow account and role.

## Set up

You need an IssueFlow account: see [issueflow.cloud](https://www.issueflow.cloud) to get started. The server needs you to sign in. The [documentation](https://portal.issueflow.cloud/docs) is public, so you can read it without an account.

### VS Code and GitHub Copilot

[![Install in VS Code](https://img.shields.io/badge/VS_Code-Install_IssueFlow-0098FF?style=flat-square&logo=visualstudiocode&logoColor=white)](https://insiders.vscode.dev/redirect/mcp/install?name=issueflow&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fapi.issueflow.cloud%2Fmcp%22%7D)

Or add it by hand to `.vscode/mcp.json` in your workspace, or to your user MCP configuration:

```json
{
  "servers": {
    "issueflow": {
      "type": "http",
      "url": "https://api.issueflow.cloud/mcp"
    }
  }
}
```

Start the server, open Copilot Chat in **Agent** mode, and pick the IssueFlow tools. The first time the server starts, VS Code opens a browser window. Sign in with GitHub and select **Allow**.

### Claude Code

The `issueflow` plugin connects Claude Code to IssueFlow and adds three skills:

- **board:** what's running and what's waiting on you.
- **respond:** answer a hold or gate, after you confirm.
- **get-started:** setup and "how do I" questions, answered from the docs.

```
/plugin install issueflow --marketplace xirius-ai/issueflow-plugins
```

### Claude, ChatGPT, Grok Build (formerly Cursor) and other MCP clients

Add `https://api.issueflow.cloud/mcp` as a remote MCP server or custom connector. Your client opens the GitHub sign-in when it first connects.

## Use it

Ask in plain language, for example:

- "What's waiting on me in IssueFlow?"
- "Why is issue #482 held?"
- "Show me the design for #482 and approve the gate if the tests are covered."
- "Which issues finished this week, and which ones took longest?"
- "Are any of my workers down?"
- "How do I add a security review stage to my workflow?"

Before any tool that makes a change, the client shows you what it's about to do. Approve it only when it's what you meant.

## Listing

- MCP Registry: `io.github.xirius-ai/issueflow`

## Help

- Documentation: <https://portal.issueflow.cloud/docs>
- Questions and ideas: [IssueFlow Community discussions](https://github.com/xirius-ai/issueflow-community/discussions)
- Security issues: email info@xirius.com with "Security" in the subject

## License

[MIT](LICENSE)
