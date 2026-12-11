# Legal Data Hunter Skills

A Claude / Lawve plugin that packages seven open-source legal research skills plus the [Legal Data Hunter](https://legaldatahunter.com) MCP connection.

Legal Data Hunter is a worldwide open-source legal database: 86M+ laws, judgments and doctrine from 230+ jurisdictions, each linked to its official source. Built for lawyers, by lawyers.

The skills teach an agent how to research, cite and structure legal work with that data. This package is built from [`legaldatahunter/skills`](https://github.com/legaldatahunter/skills) at commit `bf0e84a`.

## Skills

| Skill | Use it for |
|---|---|
| `legal-research` | General legal research: statutes, case law, official doctrine, single or multi-jurisdiction questions, memo-style answers |
| `legal-citations` | Citation discipline: verified inline links, no invented URLs, Sources section |
| `resolve-citation` | Turning one citation or informal reference (ECLI, CELEX, article, docket number) into the exact document and a verified URL |
| `cross-border-comparison` | Side-by-side comparison of how several jurisdictions treat the same question |
| `multi-issue-memo` | Long-form memo that resolves each enumerated sub-issue with its own statute and leading case |
| `legal-risk-assessment` | Severity × likelihood scoring per jurisdiction and escalation to outside counsel |
| `install-legal-data-hunter` | Installing and verifying the MCP server from inside the agent |

Skills load on demand. In Claude Code you can also run one explicitly with `/legal-research`.

## Bundled MCP server

The plugin's `.mcp.json` points at the Legal Data Hunter MCP:

```
https://legaldatahunter.com/mcp
```

On first use, sign in with GitHub or Google in the browser (OAuth). There is no API key. Every account has a free daily allowance; paid plans are at https://legaldatahunter.com/pricing. Setup help for other clients is at https://legaldatahunter.com/connect.

## Install

Upload `legal-data-hunter-skills.zip` on [Lawve](https://lawve.ai/new/plugin), or in Claude: Customize → Plugins → Add → Upload plugin. The archive has the plugin folder at the top level, with the manifest at `.claude-plugin/plugin.json`.

For Claude Code from the extracted folder:

```bash
claude plugin --plugin-dir ./legal-data-hunter-skills
```

The same skills can also be installed from the source repository with `npx skills add legaldatahunter/skills`.

## Disclaimer

Legal Data Hunter assists with legal workflows but does not provide legal advice. Have qualified professionals review the output.

## License

[MIT](LICENSE) © 2026 Legal Data Hunter, Inc.

## Links

- Product: https://legaldatahunter.com
- Connect guide: https://legaldatahunter.com/connect
- Docs: https://legaldatahunter.com/docs
- Pricing: https://legaldatahunter.com/pricing
- Source: https://github.com/legaldatahunter/skills
- Support: https://legaldatahunter.com/support or zach@legaldatahunter.com
