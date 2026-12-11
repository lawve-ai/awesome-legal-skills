# Collection Playbook — Preserve, Map, Collect, Verify

Read at Stage 1. The legal frame first, then the mechanics. Everything here exists to make two sentences true later: *"Counsel supervised the identification, preservation, and collection of the client's documents"* (the certification), and *"Nothing was lost"* (the spoliation defense).

Contents: §1 Why counsel runs this · §2 Preservation, day one · §3 The source-map interview · §4 Per-source collection mechanics · §5 Provenance · §6 Verification · §7 When to bring in a forensic vendor

---

## §1 Why counsel runs this (the self-collection cases)

Identification, preservation, and collection duties belong to counsel and are not delegable to the client. *DR Distributors, LLC v. 21 Century Smoking, Inc.*, 513 F. Supp. 3d 839 (N.D. Ill. 2021), is the catalog of what not to do: oral hold instead of written; no custodian interview, so counsel never learned about the personal email and ephemeral chat; auto-delete never disabled; unsupervised self-collection; no follow-up when the production looked thin — fees against clients *and* former counsel. *EEOC v. M1 5100 Corp.*, 2020 WL 3581372 (S.D. Fla. 2020): the Rule 26(g) certification requires counsel's "knowledge of, supervision over, or participation in" the search and collection; unsupervised self-collection by an interested party had to be redone. The *Zubulake* line adds that the hold must be monitored and re-issued, not fired once. *Zubulake v. UBS Warburg LLC*, 229 F.R.D. 422 (S.D.N.Y. 2004).

For an individual plaintiff, some self-collection is unavoidable — the fix is making it **supervised**: written instructions per source, execution on a screen-share or in the office with counsel or staff watching, and an attorney verification pass afterward. Each of those three is documented, and the documentation is the defense.

## §2 Preservation, day one

Send the client written hold instructions at engagement (template in `output-templates.md` § Hold letter), covering:

- **Texts:** iPhone — Settings → Apps → Messages → Keep Messages → **Forever** (the 30-day/1-year auto-delete setting is the single most common destroyer of plaintiff ESI; note Messages-in-iCloud syncs deletions across devices). Android — disable "Delete old messages" in the messaging app. Disable disappearing-message timers in Snapchat/Signal/Telegram/WhatsApp.
- **Devices:** do not trade in, factory-reset, or discard the current or any prior phone. Old phones: airplane mode, charged occasionally, in a drawer at the office if possible.
- **Social media: change nothing retroactively.** No deleting posts or photos, no deactivating accounts (deactivation has been treated as spoliation, *Gatto v. United Air Lines*, 2013 WL 1285285 (D.N.J. 2013)). "Cleaning up" Facebook cost the lawyer $542,000 and a five-year suspension and the client $180,000 in *Allied Concrete Co. v. Lester*, 736 S.E.2d 699 (Va. 2013). What IS permissible: tightening privacy settings and not posting *going forward*, provided existing content is preserved.
- **Apps and accounts:** do not delete apps (local data goes with them); do not let email accounts lapse; preserve voicemails promptly (carriers purge on short cycles — save via share-sheet as audio files).
- **The frameworks the letter is protecting against:** Fed. R. Civ. P. 37(e) (loss + duty + no reasonable steps + irreplaceable → curative measures; intent to deprive → adverse inference or worse); Texas, *Brookshire Bros., Ltd. v. Aldridge*, 438 S.W.3d 9 (Tex. 2014) (duty arises at "substantial chance" of claim; judge decides; spoliation instruction generally requires intentional destruction, including willful blindness). The duty attached, at latest, when the client hired the firm to bring the claim.

Get the letter **signed and returned**, calendar a re-confirmation at each discovery milestone, and record both in `collection/`.

## §3 The source-map interview

Run it recorded or with a completed checklist (template in `output-templates.md` § Source map), before anything is collected. Coverage:

- **Devices:** current phone(s) — model, carrier, backup habits; prior phones and where they are; tablets, computers, smartwatch; dashcam; home cameras.
- **Accounts:** every email address (personal, old, school, junk-signup), cloud storage (iCloud/Google/OneDrive/Dropbox), photo libraries and sync status.
- **Messaging:** SMS/iMessage, WhatsApp, Facebook Messenger, Instagram DM, Snapchat, Signal/Telegram (disappearing settings? — flag immediately), GroupMe, anything else in the app drawer.
- **Social:** every platform, every handle, including abandoned accounts.
- **Other people's devices:** spouse/family/friends holding relevant threads or post-incident photos — they may need their own preservation letters.
- **Employment sources** (employment and retaliation matters): what the client lawfully possesses now — personal copies of schedules, texts with supervisors, pay stubs. **Warn explicitly against** logging into employer systems post-separation or taking confidential material; employer-side ESI comes through discovery, and self-help creates after-acquired-evidence and misappropriation problems.
- **Medical:** provider list; patient portals (MyChart supports full-record download); pharmacies; health/fitness apps (Apple Health exports; activity data cuts both ways — collect early, evaluate before anyone relies on it).
- **Damages:** W-2s/1099s/paystubs, tax returns (collect, hold close — see `responding-rules.md` §8), benefits statements, job-search records, receipts.

For every source: relevant date range, auto-delete risk (fix on the spot), who controls it, planned collection method, status. The completed map is the master coverage document — Stage 2's inventory is checked against it, and "reasonable inquiry" is measured by it.

## §4 Per-source collection mechanics

Written steps per source; client executes supervised. Current specifics change — verify against current OS/app versions when executing; the principles (full-fidelity export, metadata intact, original preserved) do not change.

| Source | Method | Notes |
|---|---|---|
| iPhone texts | Encrypted local backup (Finder/iTunes) + extraction via iMazing or similar → PDF/CSV/Excel per thread with timestamps and attachments | Encrypted backup captures more (health, call logs). Screenshots are the last resort: no metadata, crop-prone, easily challenged — a fabricated-screenshot case ended in dismissal and fees, *Rossbach v. Montefiore Med. Ctr.*, 81 F.4th 124 (2d Cir. 2023). If screenshots must be used, capture the full thread including the contact card, and keep the phone available |
| Android texts | SMS Backup & Restore (XML export, full timestamps) | Google Takeout does NOT include SMS/RCS |
| WhatsApp | Per-chat Export Chat → .txt + media | Export caps (~40k messages / 10k with media) — large threads need backup-level extraction |
| Gmail | Google Takeout → MBOX | Preserves full headers/Message-IDs; filter by label to scope. Never collect by forwarding individual emails — it rewrites headers |
| Outlook / M365 | File → Open & Export → Import/Export → PST | Same no-forwarding rule |
| Facebook / Instagram | Accounts Center → Download Your Information → JSON (for processing; HTML for reading), media quality High, full date range | Includes posts, comments, Messenger/DM threads, activity log. Known completeness gaps at thread edges — spot-check against the app |
| Photos / video | AirDrop with original quality, USB transfer, or original-quality cloud download | Texting/MMS and social re-uploads recompress and **strip EXIF** — capture time and GPS are often the evidentiary point |
| Voicemail | Share-sheet → save as audio file | Do it at the interview; carriers purge |
| Medical portals | MyChart → Download My Record (PDF/ZIP); per-provider requests for the rest | Portal download ≠ the certified record set; use both as needed |
| Health / fitness | Apple Health → Export All Health Data (ZIP/XML); vendor account exports | Evaluate before relying — it's discoverable once identified as a source |

## §5 Provenance

Every collected item or export gets a provenance record (the intake script scaffolds this): source device/account and owner; collection method and tool + version; who collected; date-time; original filename/path; hash (SHA-256) for key files; where the original and the working copy live. Originals are read-only; work happens on copies. This is chain-of-custody lite — proportionate to civil practice, sufficient to authenticate under Tex. R. Evid. 901 (see *Butler v. State*, 459 S.W.3d 595 (Tex. Crim. App. 2015) on text-message authentication) and to answer "where did this come from" at a deposition three years later.

## §6 Verification (the pass that makes it counsel's collection)

After intake, the attorney or reviewing staff:

1. Reconciles the inventory against the source map — every mapped source collected, or a written reason why not (with a proportionality or accessibility basis where that's the reason).
2. Spot-checks known-important threads and dates: the incident week, the key custodian conversations, the documents the client described from memory at intake. If the client says "I texted my supervisor that night" and the export has no such thread, find out why now.
3. Asks the negative-space question from the producing side: what would opposing counsel expect this plaintiff to have, and is its absence explainable? (Absences get explained in the defensibility memo, before they get characterized by someone else.)
4. Records the pass in the defensibility memo.

## §7 When to bring in a forensic vendor

Escalate past guided self-collection when: deletion already happened (recovery + the 37(e) record both need forensics); authenticity of key messages will be contested; the other side has moved for device inspection (a forensically sound collection is the best *Weekley Homes* answer — it defeats the "defaulted on its obligations" predicate); or the damages justify it. Mobile collections at single-device scale are commonly a few hundred dollars — cheap against one spoliation motion. Document the choice either way.
