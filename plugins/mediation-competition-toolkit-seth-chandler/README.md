# Mediation Competition Toolkit

This cross-platform plugin packages two complementary legal-education skills:

- `mediation-problem-generator` creates original commercial mediation-competition problems,
  confidential packets, an author-only case model, and validation records.
- `mediation-problem-validator` independently audits completed general and confidential packets
  for consistency, mediation usefulness, settlement design, information asymmetry, and
  competition readiness.

## Suggested workflow

1. Use the generator when starting from a topic, dispute sketch, or existing general packet.
2. Preserve the generator's author-only model and validation history separately from participant
   packets.
3. Use the validator as a distinct audit after the three participant packets are complete.
4. If the validator recommends repairs, authorize edits expressly and propagate them through the
   source-of-truth model and every affected packet before re-auditing.

The skills also work independently. The validator does not require that the generator created the
packets, and the generator does not mark an external validation as completed unless it actually ran.

## Confidentiality

Do not upload real privileged, confidential, personal, or client information unless authorized and
consistent with the host's privacy, retention, and security terms. Author-only files and opposing
confidential packets must remain separated from participant-facing materials.

## Distribution

This is one plugin, not two unrelated submissions. Upload the complete ZIP to Lawve's **Add a new
Plugin** form so the generator and validator are distributed together as one installable unit.

The archive includes both current plugin manifests:

- `.codex-plugin/plugin.json` for ChatGPT and Codex.
- `.claude-plugin/plugin.json` for Claude-compatible plugin hosts and Lawve's current plugin intake.

Both manifests point to the same plugin identity and the same root-level `skills/` directory. The
two standalone Lawve skill ZIPs may still be published separately if individual listings are useful,
but they are not a substitute for this combined plugin listing.

## License

Apache-2.0. See `LICENSE` and `NOTICE`.
