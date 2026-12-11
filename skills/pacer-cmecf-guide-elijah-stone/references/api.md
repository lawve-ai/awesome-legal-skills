# PACER APIs — Authentication and PCL Search

## Contents

- [Environments](#environments)
- [Authentication API](#authentication-api)
- [PCL API](#pcl-api)


This reference covers the two public PACER APIs: the **Authentication API** (used to get and invalidate a token) and the **PCL API** (REST search across the federal-court index). There is no public API for filing or for pulling per-court CM/ECF docket reports — those live at each court's CM/ECF site.

## Environments

Two completely separate environments. Production fees apply; QA is free. **Always develop and test in QA first.**

| Purpose | QA URL | Production URL |
|---|---|---|
| Account registration | `qa-pacer.uscourts.gov` | `pacer.uscourts.gov` |
| Authentication | `qa-login.uscourts.gov` | `pacer.login.uscourts.gov` |
| PCL API | `qa-pcl.uscourts.gov` | `pcl.uscourts.gov` |

Register a separate QA account at `https://qa-pacer.uscourts.gov` (it's free; you can skip the credit-card portion). The QA account activates overnight and only works in QA. Some QA features may lag production.

The XSDs (XML schema definitions) for all request/response types are on the PACER Developer Resources page.

---

## Authentication API

Endpoint: `POST https://{authenticationurl}/services/cso-auth`

Returns a `nextGenCSO` token — a 128-character string that authenticates all subsequent calls. **Reuse the token until it expires**; don't re-authenticate per search. The PCL API will rotate tokens by returning a new value in the `X-NEXT-GEN-CSO` response header — capture and update when this happens.

### Request fields

| Field | Required | Notes |
|---|---|---|
| `loginId` | yes | PACER username |
| `password` | yes | PACER password |
| `clientCode` | optional | Tags billing transactions; mandatory if the account/PAA requires one for searching. Without it you can still log in but search privileges are blocked. |
| `otpCode` | required if MFA enrolled | 6-digit TOTP from an auth app, or a single-use backup code |
| `redactFlag` | **required for filers** | Must be `"1"`. Affirms compliance with redaction rules (SSN/TIN, DOB, minor-children names, financial accounts, criminal-case home addresses). Filing-level accounts will fail auth without it. |

### Response

`loginResult`, `nextGenCSO`, `errorDescription`. `loginResult` of `0` is success. A non-empty `errorDescription` may still accompany a successful login (e.g., "client code missing" warning that limits search but allows other activities).

### Examples

**JSON:**
```http
POST https://pacer.login.uscourts.gov/services/cso-auth
Content-Type: application/json
Accept: application/json

{
  "loginId": "yourpacerusername",
  "password": "yourpacerpassword",
  "clientCode": "matter-1234",
  "otpCode": "123456",
  "redactFlag": "1"
}
```

Response:
```json
{
  "nextGenCSO": "<128-char token>",
  "loginResult": "0",
  "errorDescription": ""
}
```

**XML:**
```xml
<?xml version="1.0" encoding="UTF-8"?>
<CsoAuth>
  <loginId>yourpacerusername</loginId>
  <password>yourpacerpassword</password>
  <clientCode>matter-1234</clientCode>
  <otpCode>123456</otpCode>
  <redactFlag>1</redactFlag>
</CsoAuth>
```

**cURL:**
```bash
curl --location --request POST 'https://pacer.login.uscourts.gov/services/cso-auth' \
  --header 'Content-Type: application/json' \
  --data '{
    "loginId":"yourpacerusername",
    "password":"yourpacerpassword",
    "otpCode":"123456"
  }'
```

### Logout

`POST https://{authenticationurl}/services/cso-logout` with `{"nextGenCSO": "<token>"}` invalidates the token. Subsequent calls with that token will fail. Same JSON/XML/cURL patterns as auth.

### Cookies vs. headers

The auth API documentation describes setting `nextGenCSO` and `PacerClientCode` as cookies for browser flows. The PCL API instead requires them as request headers (`X-NEXT-GEN-CSO`, `X-CLIENT-CODE`). When wiring the auth response into PCL calls, transfer the token to the header, not a cookie. This is the most common point of confusion when going from the auth doc to the PCL doc.

### Generating the OTP programmatically (TOTP)

When MFA is required, the OTP can come from an auth app *or* be generated in code from the secret key shown in Manage My Account → Manage MFA Settings → "show secret key." Standard TOTP: 6 digits, 30-second window, base32-encoded secret.

Java (using `com.eatthepath.otp.TimeBasedOneTimePasswordGenerator` and Apache Commons Codec `Base32`):

```java
TimeBasedOneTimePasswordGenerator totp =
    new TimeBasedOneTimePasswordGenerator(Duration.ofSeconds(30));
String base32SecretKey = "QA36DEZ5EBAV5PSI5URBQLSNVBJZH2PJ";  // example only
byte[] decodedKey = Base32.builder().get().decode(base32SecretKey);
SecretKey secretKey = new SecretKeySpec(decodedKey, totp.getAlgorithm());
int otp = totp.generateOneTimePassword(secretKey, Instant.now());
System.out.printf("One-Time Password: %06d%n", otp);
```

Python equivalent (using `pyotp`):

```python
import pyotp
otp = pyotp.TOTP("QA36DEZ5EBAV5PSI5URBQLSNVBJZH2PJ").now()
```

### Common auth errors

| Symptom | Cause | Fix |
|---|---|---|
| `errorDescription` warns "required Client Code was not entered" but you still got a token | Account requires client code for searching | Add `clientCode` to request; logging in for non-search purposes still works without it |
| "your current account has been disabled" | Account suspended (typically for unpaid balance or court action) | Call PSC: 800-676-6856 |
| "All filers must redact …" | `redactFlag` missing on filer account | Add `"redactFlag": "1"` |
| `loginResult: "13"` — "Invalid username, password, or one-time passcode" | Wrong creds or missing/wrong OTP | Verify credentials; if MFA enrolled, supply current OTP from app or unused backup code |

---

## PCL API

Base URL: `https://{pclapiurl}/pcl-public-api/rest`

REST. JSON or XML. Same searches as the PCL UI, same data set. Cases or parties, immediate or batch.

### Required headers on every request

- `Content-Type: application/json` (or `application/xml`)
- `X-NEXT-GEN-CSO: <128-char token from auth>`
- `Accept: application/json` (optional; default is JSON)
- `X-CLIENT-CODE: <code>` (optional; tags transactions for billing)

Missing/expired token → `401`. Invalid search field → `406`.

### Endpoints

**Immediate searches** — first 54-row page returned synchronously; paginate with `?page=N` (zero-indexed). Max 5,400 rows / 100 pages. Each page is billed as it's fetched.

| Method | Path | Description |
|---|---|---|
| `POST` | `/cases/find?page=N&sort=...` | Case search |
| `POST` | `/parties/find?page=N&sort=...` | Party search |

**Batch searches** — async; up to 108,000 rows / 2,000 pages. Submit, poll status, download once, then delete. Limit of ~10 concurrent/stored batch jobs per user (subject to change). Billed once at download.

| Method | Path | Description |
|---|---|---|
| `POST` | `/cases/download` | Start case batch — returns `reportId` |
| `POST` | `/parties/download` | Start party batch — returns `reportId` |
| `GET` | `/cases/download/status/{reportId}` | Status: `WAITING` / `RUNNING` / `COMPLETED` / `FAILED` (free) |
| `GET` | `/parties/download/status/{reportId}` | (free) |
| `GET` | `/cases/reports` | List all current case batch jobs (free) |
| `GET` | `/parties/reports` | List all current party batch jobs (free) |
| `GET` | `/cases/download/{reportId}` | Download results (billed once) |
| `GET` | `/parties/download/{reportId}` | Download results (billed once) |
| `DELETE` | `/cases/reports/{reportId}` | Remove batch job (returns 204) |
| `DELETE` | `/parties/reports/{reportId}` | Remove batch job (returns 204) |

Always delete batch jobs after download — there's a stored-job cap and you'll hit it.

### Sample case search

```http
POST https://pcl.uscourts.gov/pcl-public-api/rest/cases/find
Content-Type: application/json
Accept: application/json
X-NEXT-GEN-CSO: <token>

{ "caseNumberFull": "1:2002bk20340" }
```

Response (abridged):
```json
{
  "receipt": {
    "transactionDate": "2020-12-18T11:01:48.267-0600",
    "billablePages": 1,
    "loginId": "yourpacerusername",
    "search": "All Courts; Case Number 90150; Page: 1",
    "description": "All Court Types Case Search",
    "csoId": 3655344,
    "reportId": "e9c66eab-80b0-48fe-bcbe-62eec7bf59b8",
    "searchFee": ".10"
  },
  "pageInfo": { "number": 0, "size": 54, "totalPages": 1, "totalElements": 6, "first": true, "last": true },
  "content": [
    {
      "courtId": "ilsbk", "caseId": 998881, "caseYear": 2000, "caseNumber": 90150,
      "caseOffice": "1", "caseType": "ap", "caseTitle": "Bayne and Internal Revenue Service",
      "dateFiled": "2000-11-23", "effectiveDateClosed": "2001-02-28",
      "jurisdictionType": "Bankruptcy", "caseNumberFull": "1:2000ap90150"
    }
  ]
}
```

### Sample party search by SSN (bankruptcy)

```json
{
  "lastName": "smith",
  "ssn": "123456789"
}
```

Last name (or entity name) is mandatory whenever `ssn` or `ssn4` is supplied.

### Searchable case fields (request body)

**All court types:**
- `jurisdictionType` — `ap` | `bk` | `cr` | `cv` | `mdl`
- `caseId` — internal sequential ID (integer)
- `caseNumberFull` — accepts `yy-nnnnn`, `yy-tp-nnnnn`, `yytpnnnnn`, `o:yy-tp-nnnnn`, etc. (case type and office ignored on appellate)
- `caseTitle` — text, "starts-with" by default, max 254 chars
- `caseOffice` — single character
- `caseNumber` — 5-digit sequence
- `caseType` — `List[String]`, max 6 chars per value
- `caseYear` — 2-digit or 4-digit
- `courtId` — `List[String]`; see codes reference for valid IDs and regions, max 6 chars
- `dateFiledFrom`, `dateFiledTo` — `yyyy-MM-dd`
- `effectiveDateClosedFrom`, `effectiveDateClosedTo` — `yyyy-MM-dd`

**Bankruptcy only:**
- `federalBankruptcyChapter` — `List[String]` of `"7"`, `"9"`, `"11"`, `"13"`, `"15"`, `"304"`
- `dateDismissedFrom`, `dateDismissedTo`
- `dateDischargedFrom`, `dateDischargedTo`

**Civil and appellate:**
- `natureOfSuit` — `List[String]`, 3 digits civil / 4 digits appellate

**JPML:**
- `jpmlNumber` — integer up to 6 digits

### Searchable party fields

A party search must include at least one of: last name, SSN/SSN4 (with last name), or a date-range field. Party fields *plus* an optional nested `courtCase` object (which accepts the case-search fields) lets you constrain.

| Field | Type | Notes |
|---|---|---|
| `lastName` | string | Or entity name. "Starts with" unless `exactNameMatch: true`. |
| `firstName` | string | "Starts with" unless `exactNameMatch: true`. |
| `middleName` | string | "Starts with" unless `exactNameMatch: true`. |
| `generation` | string | Suffix (Jr, III, MD); exact match, case-sensitive, max 5. |
| `partyType` | string | Court-defined; meaning varies by court. |
| `role` / `partyRole` | `List[String]` | Court-defined. **Not received for appellate cases**, so any role filter excludes appellate hits. |
| `exactNameMatch` | boolean | Default false → "starts with" matching. |
| `caseYearFrom`, `caseYearTo` | integer | 4-digit. |
| `jurisdictionType` | string | Same enum as case search. |
| `ssn` | string | Bankruptcy debtors only; full SSN, dashes optional. Last name required. |
| `ssn4` | string | Last 4 of SSN. Last name required. |
| `reportId` | string | Echoed back; useful for client-side correlation. Doesn't filter. |
| `courtCase` | object | Nest case-search fields here to constrain party search by case attributes. |

Example — parties named "Smith" in cases filed on/after 1/1/2010:
```json
{
  "lastName": "Smith",
  "courtCase": { "dateFiledFrom": "2010-01-01" }
}
```

Note: search field names are case-sensitive; values are not.

### Sorting

URL parameter `sort=field,DIRECTION`. Multiple sort params allowed; first is primary. Direction is `ASC` or `DESC`.

```
?sort=caseYear,DESC&sort=caseType,ASC
```

**Sortable case fields:** `courtId`, `caseId`, `caseYear`, `caseNumber`, `caseOffice`, `caseType`, `caseTitle`, `dateFiled`, `effectiveDateClosed`, `dateReopened`, `dateDismissed`, `dateDischarged`, `bankruptcyChapter`, `dispositionMethod`, `jointDispositionMethod`, `jointDismissedDate`, `jointDischargedDate`, `jointBankruptcyFlag`, `natureOfSuit`, `jurisdictionType`, `jpmlNumber`, plus various MDL and civil-status fields (`mdlCourtId`, `mdlExtension`, `mdlTransfereeDistrict`, `mdlLittype`, `mdlStatus`, `mdlDateReceived`, `mdlDateOrdered`, `mdlTransferee`, `civilDateInitiate`, `civilDateDisposition`, `civilDateTerminated`, `civilStatInitiated`, `civilStatDisposition`, `civilStatTerminated`, `civilCtoNumber`, `civilTransferee`).

**Sortable party fields:** `courtId`, `caseId`, `caseYear`, `caseNumber`, `lastName`, `firstName`, `middleName`, `generation`, `partyType`, `role`, `jurisdictionType`, `seqNo`, `aliasEq`, `aliasType`, `description`.

⚠ Sorting *re-runs the search* against the server. PCL UI explicitly warns this generates a new billable transaction; the API behaves the same way. If you can sort client-side after one fetch, do it.

### Pagination

`?page=N` (0-indexed). Each page is 54 rows. The server response's `pageInfo` block tells you `totalPages`, `totalElements`, `first`, `last`. Pages are billed as fetched at $0.10 each (10¢/billable page).

If a search would produce more than 5,400 rows, the immediate API can't return them all — switch to a batch download (max 108,000 rows). Plan for this in any code that pages.

### Response codes

Standard JAX-RS / HTTP. The most common ones:

| Code | Meaning in this API |
|---|---|
| `200 OK` | Successful search/result fetch |
| `204 No Content` | Successful DELETE of a batch job |
| `400 Bad Request` | Malformed request, invalid argument, "Report Running" exception, "Stopped" exception |
| `401 Unauthorized` | Missing/expired `X-NEXT-GEN-CSO`. Re-authenticate. |
| `404 Not Found` | Report ID doesn't exist (or is hidden from this user) |
| `406 Not Acceptable` | Validation exception — bad search field, value out of range, etc. |
| `429 Too Many Requests` | Rate-limited; back off and retry |
| `500 Internal Server Error` | Report failed; other server-side errors |

### Common batch pattern

```
1. POST /cases/download with the search body  →  reportId, status=WAITING
2. Poll GET /cases/download/status/{reportId} every ~30s  →  COMPLETED
3. GET /cases/download/{reportId}  →  full result set (billed once)
4. DELETE /cases/reports/{reportId}  →  free up your stored-job slot
```

### Writing automation against this

A few things to budget for:

- **Token rotation.** Always check the `X-NEXT-GEN-CSO` response header on every PCL call and update your stored token if it changed. Don't blindly cache the auth-call token forever.
- **Token expiry behavior.** When the token expires you'll get `401`. Handle by re-calling cso-auth and retrying once. Avoid doing this in the middle of a large batch loop without a guard or you'll thrash.
- **Cost discipline.** Sorting, paging, and re-running searches all bill. Build in confirmation prompts for non-trivial result sets, and prefer batch over deep immediate paging when you know the search will be wide.
- **QA-first.** All code paths should be exercised against `qa-pcl.uscourts.gov` before pointing at production. QA results are unbillable but features lag slightly.
- **Court-specific docket pulls.** Beyond the PCL index, pulling the actual docket report or filed PDFs requires hitting the per-court CM/ECF. There's no documented public REST API for this; the typical approach is HTTP requests to the court's CM/ECF URLs (the `login_url` field in `references/court-cmecf-lookup-data.json`), authenticated with the same `nextGenCSO` token. Each court's HTML structure is largely standardized but local variations exist — write parsers defensively and test against multiple courts.
- **Don't poll the auth endpoint.** Authenticate once, reuse the token, watch for 401, then re-auth.
