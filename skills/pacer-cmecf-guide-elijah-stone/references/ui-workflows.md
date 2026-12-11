# UI Workflows — Registration, Login, MFA, Manage My Account, PAA, Maintenance

## Contents

- [Registration paths](#registration-paths)
- [Logging in to CM/ECF](#logging-in-to-cmecf)
- [Manage My Account (the user's hub)](#manage-my-account-the-users-hub)
- [Maintenance Tab — what each item does](#maintenance-tab--what-each-item-does)
- [Multifactor Authentication (MFA)](#multifactor-authentication-mfa)
- [PACER Administrative Account (PAA)](#pacer-administrative-account-paa)
- [Quick navigation cheat sheet](#quick-navigation-cheat-sheet)
- [Saving and printing](#saving-and-printing)
- [When to call the PSC vs. the court](#when-to-call-the-psc-vs-the-court)


This is the operational how-to for the PACER website (`pacer.uscourts.gov`) and CM/ECF court sites. Use it when the user is asking step-by-step "how do I…" questions, or when they're stuck on a particular screen. For programmatic equivalents (auth tokens, etc.) see `references/api.md`.

---

## Registration paths

Start at `pacer.uscourts.gov` → **Register for an Account**. If unsure which type, the **Registration Wizard** asks a few questions and routes to the right path. There is **no registration fee** for any account type.

### Case Search Only

The most common path. From "Register for an Account" → **Case Search Only** → **Register for a PACER Account**.

- Provide a credit card → search activated immediately upon validation/review.
- No credit card → an authentication token arrives by U.S. mail in 7–10 business days.
- Registering from outside the U.S. → enter five zeros (`00000`) in the Zip Code field.

### Attorney filer (nationwide centralized admissions/e-file)

The Federal Judiciary's centralized attorney admissions and e-file registration runs through `pacer.uscourts.gov`. The flow:

1. **Submit admissions/e-file registration on PACER website.** If you already have an upgraded PACER account, log in to **Manage My Account** → Maintenance tab → **Attorney Admissions/E-File Registration**.
2. **Apply for admissions/e-file registration in each court individually.** Once you've completed registration in one court, the same username/password lets you apply to others. Search privileges are nationwide automatically; e-filing privileges are court-by-court.
3. **PSC forwards registration to court.** PACER Service Center transmits the request to the chosen court for verification and processing. You can't file restricted-access material until that court processes the request.
4. **Wait for the court's reply.** Processing time varies. You'll get an email notification with the determination.

For specific court procedures and admissions requirements, use the **Court CM/ECF Lookup** tool to find your court and contact the Clerk's Office.

### Non-attorney filer (pro se, court reporters, agents, creditors, trustees)

Same four-step structure as attorney filer. Important caveats:

- **Not all courts accept all non-attorney filer types.** If the selected court doesn't allow your category, you can't register at that court — its option simply won't be available.
- The federal judiciary is rolling out a nationwide centralized non-attorney e-file registration over several years; coverage varies.

For court-specific procedures: Court CM/ECF Lookup → contact Clerk's Office.

### District/Bankruptcy filer (legacy registration path)

If a user has a **legacy** (pre-NextGen) PACER account, they must complete a separate e-file registration to request filing privileges through the centralized website. They don't have to re-register at each court's site, but each court must individually grant e-filing privileges.

For courts not yet on NextGen — increasingly rare — registration for filing is wholly separate from PACER, and is handled directly with each court.

### Appellate filer

All appellate courts have converted to **NextGen** CM/ECF, so PACER and e-filing share one account. If a user has a legacy account, they must complete a separate e-file registration through the centralized site.

---

## Logging in to CM/ECF

1. **Find the court** in the Court CM/ECF Lookup. The login URL pattern is generally `http://ecf.<court>.uscourts.gov`, where `<court>` = state + division-letter (if any) + court-type-letter. Examples:
   - Texas Northern Bankruptcy: `http://ecf.txnb.uscourts.gov`
   - Texas Northern District: `http://ecf.txnd.uscourts.gov`
   - California Central District: `http://ecf.cacd.uscourts.gov`
   - For an authoritative URL, use the bundled lookup: `python3 scripts/lookup_court.py login <court_id>`.
2. **Use the court's website link** rather than the bare ECF URL when in doubt — courts run different CM/ECF versions and may format pages differently.
3. **Enter PACER credentials.** Once authenticated at one court, you can navigate to other courts' CM/ECF in the same session without logging in again.

Note: not every court runs the same CM/ECF version. Layout and minor feature availability differ. Release 1.9 (Feb 2026) introduced bug fixes including: allowing Diversity (Jurisdiction 4) + NOS 890 in district CM/ECF; fixing the Docket Report appendix to include only user-selected items; and fixing "View Multiple Documents" so selections persist across Back/Download Selected actions.

---

## Manage My Account (the user's hub)

`pacer.uscourts.gov` → top-right **Log in to…** → **Manage PACER Account**. After login, you see five tabs:

### Settings tab

- **Change Username**
- **Change Password** — minimum 8 characters; letters, numbers, and underscore/period/exclamation acceptable. Changes are immediate.
- **Manage MFA Settings** — enroll/manage MFA (see *MFA* section below).
- (Various security/preference options depending on account type.)

### Maintenance tab

This is where most ongoing account self-service happens — see the dedicated *Maintenance Tab* section below.

### Filing tab (relevant tabs only)

- **Non-Attorney E-File Registration** — initiate non-attorney e-file at a court.
- **Attorney Admissions/E-File Registration** — same for attorneys.
- **Check E-File Status** — visible only after at least one e-file registration has been submitted.
- **E-File Registration/Maintenance History** — history of admissions/e-file requests.

### Payments tab

Hidden until the account is activated. Then:

- **Make One-Time PACER Fee Payment** — pay a balance or any amount.
- **Manage My Stored Payment Information** — store a default card for filing/admissions fees, or for automatic PACER fee payment.

### Usage tab

- **View Quarterly Invoice / Statement of Account.**
- **View Detailed Transactions** — searchable by date, court, client code. The single best place to audit billing.

---

## Maintenance Tab — what each item does

Path: Manage My Account → Maintenance.

### Update Personal Information

Name, generation, prefix, suffix. If registered in NextGen CM/ECF courts, changes are forwarded to those courts — but each court can accept or reject the change.

### Update Address Information

Firm/office name, address, phone. The **Apply Updates to Selected Courts** section lets you tick PACER and any registered NextGen courts; each court's current address is shown for comparison. Updates aren't immediate at the courts — they're sent for processing. NextGen courts may require a **Reason for update** and an **Apply update to** dropdown selection, with the court making the final decision on which case(s) the address applies to.

### Update E-Filer Email Noticing and Frequency

Manages **NEF/NDA** (Notice of Electronic Filing / Notice of Docket Activity) preferences for registered NextGen courts. Set primary email, secondary email (Appellate only), email frequency, and email format. Changes apply to the courts you tick.

For District/Bankruptcy courts, additional email addresses (beyond primary) must be added through the court's **CM/ECF Maintain Your Account** utility — not here.

### Display Registered Courts

Lists every NextGen CM/ECF court where you have e-file privileges. Each court hyperlinks straight into its NextGen landing page.

### Check E-File Status

For each registered court, click **Check** to retrieve current status. Possible values: **Active**, **Pending**, **Suspended**, **Rejected**, **Not Active**, or **Not Available**. Some courts also offer **Request Deactivation** here — be deliberate about clicking it; it sends the court a request to deactivate filing privileges.

### E-File Registration/Maintenance History

A timestamped record of changes made to your registered NextGen courts (submission and processing dates).

### Attorney Admissions/E-File Registration / Non-Attorney E-File Registration

Same as the Filing tab entries — initiate or extend e-file at a court.

---

## Multifactor Authentication (MFA)

**Required** for users with filing or any CM/ECF-level access. Optional but strongly recommended for PACER-search-only users. PACER prompts at login if you're required and not yet enrolled — three skips, then the account is restricted until enrolled.

Two methods, settable independently:

1. **Authentication app** (recommended).
2. **Backup codes** (less ideal — 10 single-use codes, easy to lose).

Both can coexist. If you're required to have MFA, you must keep at least one method active — you can't delete the last one.

### Enrolling — authentication app

Manage My Account → Settings → **Manage MFA Settings** → **Add App**.

1. **Click Add App.** PACER emails a security code to verify the request. (Tip: have the auth app open on the device before starting; if the email doesn't arrive, check the junk folder. Multiple wrong attempts may force restart of the enrollment.)
2. **Enter the security code from the email.**
3. **Enter a nickname** for the app. If adding multiple, each must have a unique nickname. For shared accounts, nicknames like `Phone-DUO`, `JaneJ-MicrosoftAuthenticator`, `JJones-Authy` keep things sane.
4. **Add the account in the auth app.** Use the auth app's own camera to scan the QR (using the phone's general camera app may add steps the flow doesn't cover). Or enter the secret manually.
5. **Enter the passcode** the auth app generates.
6. **Confirm** and **Submit**.

Up to **5 authentication apps** per account — this is the official mechanism for sharing a PACER account with paralegals or backup users (each enrolls their own app).

The federal judiciary doesn't endorse specific apps; common options include Authy, Duo Mobile, FreeOTP, Google Authenticator, Microsoft Authenticator. Standard TOTP — 6 digits, 30-second window.

### Enrolling — backup codes

Manage MFA Settings → **Get New Codes**.

1. Click **Get New Codes.** PACER emails a security code.
2. Enter the security code.
3. Read the warning, click **Confirm.**
4. Save the 10 codes (download/print/copy buttons provided), tick "I've put my backup codes in a safe place," click **Save.**

You **cannot view backup codes again** after this screen — if lost, you must generate a new set, which invalidates the old set. Each code is single-use.

**Tip — recursive renewal:** use the *last* backup code to generate a new set of 10. Otherwise, when you run out, you'll need the email-based recovery flow.

### Logging in with MFA

1. PACER login → enter username, password, optional client code, choose PCL or a court → **Login**.
2. Prompted for a passcode → enter the auth app's current OTP, or one of your backup codes → **Submit**.
3. Tick the redaction agreement → **Continue**.

### Lost device / no backup codes

A one-time passcode to your PACER-account email lets you back in long enough to re-enroll.

1. `pacer.uscourts.gov` → Log in to… → **Manage PACER Account**.
2. Username + password → Login.
3. On the OTP prompt, click **Click here if you need a one-time passcode**.
4. Answer the security question → Submit.
5. Retrieve the OTP from the email associated with your PACER account (check junk folder if needed) → enter it → Submit.
6. **Manage MFA Settings** → add a new authentication app or generate new backup codes.

If a device was lost, **delete the authentication app entry** for that device. To get new backup codes you have to delete your current backup codes first.

### Deleting an authentication app

Manage MFA Settings → **Delete** next to the app. You'll be prompted for a backup code or passcode to confirm — and you must use a passcode generated by the app *being deleted*. Once deleted, that app's passcodes no longer work.

If you're a required-MFA user, you can't delete the last remaining method.

---

## PACER Administrative Account (PAA)

The PAA is for groups (firms, financial institutions, schools, research orgs) that want consolidated billing and centralized PACER-account management. It is **not** itself a search account and cannot access case data.

### What a PAA does and doesn't do

- ✅ Consolidate billing for multiple individual PACER accounts.
- ✅ Add/remove users, manage pending requests, view all sub-users.
- ✅ Enforce client-code policies (require, validate format).
- ✅ Update cost-center information, view quarterly invoices, statements of account, detailed transactions.
- ❌ Cannot search or file. Searching needs an attached individual account.
- ❌ Does not handle e-filing or admissions fees — those go to each individual's stored card.

### Billing rules to know

- All charges from associated individual PACER accounts accrue to the PAA.
- The **$30 quarterly waiver** applies to the PAA as a whole — total across all attached accounts must be ≤$30 to qualify.
- Organization is financially responsible for all attached accounts. Unpaid quarterly balance → PACER access suspended for *all* attached accounts.
- Past-due balance → cannot add new PACER accounts.
- Billing cycles: January, April, July, October.
- One invoice for the PAA, with per-account itemization in Manage My Account.
- PAA admin gets the invoice notification email; individual users do not get separate invoices but can view their own detailed transactions.

### Locating PAA Maintenance

`pacer.gov` → **My Account & Billing** → **Manage My Account Login** → log in with PAA credentials → **PAA Maintenance** tab.

### Common PAA tasks

- **Add an Existing PACER Account to My PAA** — Enter the target account number and last name + a Remark; submit. The end user gets an email with the Remark and a link. They log in to Manage My Account, find **View Pending Request to Join a PAA** under Settings, and Accept or Reject. Requests **expire in 15 days** if untouched.
- **Remove PACER Account(s) from My PAA** — Tick accounts to remove; the PAA stops being billed for those accounts going forward. Confirmation email sent to the user.
- **Rescind My Pending Requests** — Pull a request that hasn't been accepted/rejected yet.
- **Download List of All My PACER Accounts** — Pipe-delimited or CSV.
- **View All My PACER Accounts** — Filter by account number, contact name, status.
- **Update Cost Center Information** — Tag accounts with custom cost-center codes for billing rollups; filter by name/city/cost-center/status. Click **Clear Cost Center** on selected accounts to remove the tag.
- **View All My Requests** — History of add-account requests with statuses: Approved, Expired, Rescinded, Remove Login.

### Set PACER Billing Preferences (Settings tab on the PAA)

- Show or hide transaction receipts for individual users.
- Mandate a client code for searches, with format and a Client Code Text "hint."
- **Check Client Code** — test sample client codes against the configured format before applying.

Once configured, **Submit** applies the preferences across the PAA and all attached accounts.

### View Detailed Transactions (Usage tab on the PAA)

Filter by Sub User (single or All), Court, Client Code, Date Range, Transaction Type. Sort options provided. The default is itemized; **Summary** and **Summary Details** options provide rollups. **Download Results** exports the data — tick the box before submitting and choose a file format.

---

## Quick navigation cheat sheet

| Task | Path |
|---|---|
| Register a new account | `pacer.uscourts.gov` → Register for an Account |
| Reset password | Manage My Account → Settings → Change Password |
| Enroll MFA | Manage My Account → Settings → Manage MFA Settings |
| See or change my registered courts | Manage My Account → Maintenance → Display Registered Courts / Check E-File Status |
| Update NEF email preferences | Manage My Account → Maintenance → Update E-Filer Email Noticing and Frequency |
| Apply for e-file at a new court | Manage My Account → Maintenance → Attorney Admissions/E-File Registration (or Non-Attorney) |
| Pay a balance | Manage My Account → Payments → Make One-Time PACER Fee Payment |
| Audit my charges | Manage My Account → Usage → View Detailed Transactions |
| Add a user to my PAA | PAA login → PAA Maintenance → Add an Existing PACER Account to My PAA |
| Set client-code policy on PAA | PAA login → Settings → Set PACER Billing Preferences |
| Find a court's CM/ECF URL | `references/court-cmecf-lookup-data.json` (`scripts/lookup_court.py login <id>`) or pacer.uscourts.gov Court CM/ECF Lookup |
| Practice without billing | `qa-pacer.uscourts.gov` (separate QA account) or the demo CM/ECF training site |

---

## Saving and printing

To save a CM/ECF page: File → Save As, or Edit → copy/paste. You can save as HTML, plain text, or PDF (PDF needs a PDF writer). To print: File → Print. If the page has a frame (e.g., the Query screen separates case info with a horizontal line), click in the lower half before Print.

If Save As or Print is greyed out, the document is opening *inside* the browser; contact PSC.

---

## When to call the PSC vs. the court

| Issue | Who |
|---|---|
| Account creation, password, MFA, billing | PACER Service Center: 800-676-6856 / `pacer@psc.uscourts.gov`, 7am–6pm CT Mon–Fri |
| E-file privileges, admissions, court-specific procedures | The court's Clerk's Office (use Court CM/ECF Lookup) |
| Case data inaccuracy / docket questions | The court directly |
| API access, QA registration | PSC |
| Billing dispute | PSC — submit a Credit Request Form (mail or fax to 210-301-6441). **Never include your password.** A PSC representative will follow up. |
