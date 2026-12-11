# Codes Reference — Court IDs, NOS, Bankruptcy Chapters, Case Types, Regions

## Contents

- [Court IDs](#court-ids)
- [Search regions (production)](#search-regions-production)
- [Bankruptcy chapters](#bankruptcy-chapters)
- [Civil Nature of Suit (NOS) codes — district/civil](#civil-nature-of-suit-nos-codes--districtcivil)
- [Appellate Nature of Suit codes](#appellate-nature-of-suit-codes)
- [Common case types (`caseType` codes)](#common-case-types-casetype-codes)
- [Per-court bankruptcy/case flags](#per-court-bankruptcycase-flags)
- [PCL API response codes (REST)](#pcl-api-response-codes-rest)


This is the lookup reference for codes used across PACER and CM/ECF — the same codes that appear in case numbers, search filters, the PCL API, and docket data. The PCL API rejects invalid values with `406`, so accuracy matters.

For per-court flag codes (e.g., `CLOSED`, `DISMISSED`, `Subchapter_V`, `MEANSYES`) — which each court defines independently — use `references/court-cmecf-lookup-data.json` via `scripts/lookup_court.py flag <CODE> <courtId>`.

---

## Court IDs

The `courtId` field in the PCL API uses these abbreviations. Format: state/region abbreviation + court type (`dc` district, `bk` bankruptcy, `ca` court of appeals, `bap` bankruptcy appellate panel). Max 6 characters.

### Courts of Appeals and BAPs

| ID | Court |
|---|---|
| `01bap` | First Circuit BAP |
| `01ca` | First Circuit |
| `02ca` | Second Circuit |
| `03ca` | Third Circuit |
| `04ca` | Fourth Circuit |
| `05ca` | Fifth Circuit |
| `06ca` | Sixth Circuit |
| `07ca` | Seventh Circuit |
| `08ca` | Eighth Circuit |
| `09bap` | Ninth Circuit BAP |
| `09ca` | Ninth Circuit |
| `10ca` | Tenth Circuit |
| `11ca` | Eleventh Circuit |
| `cafc` | Federal Circuit |
| `dcca` | D.C. Circuit |

### Specialty national courts

| ID | Court |
|---|---|
| `citdc` | U.S. Court of International Trade |
| `cofc` | U.S. Court of Federal Claims |
| `jpmldc` | Judicial Panel on Multidistrict Litigation |

### District (`*dc`) and Bankruptcy (`*bk`) courts

Pattern: state abbreviation + division letter (where applicable) + `dc` or `bk`. E.g., `txndc` = Texas Northern District Court; `txnbk` = Texas Northern Bankruptcy Court; `cacbk` = California Central Bankruptcy Court.

By state (district/bankruptcy pairs):

```
ak      akdc/akbk
al      almdc/almbk, alndc/alnbk, alsdc/alsbk
ar      aredc/arebk, arwdc/arwbk
az      azdc/azbk
ca      cacdc/cacbk, caedc/caebk, candc/canbk, casdc/casbk
co      codc/cobk
ct      ctdc/ctbk
dc      dcdc/dcbk
de      dedc/debk
fl      flmdc/flmbk, flndc/flnbk, flsdc/flsbk
ga      gamdc/gambk, gandc/ganbk, gasdc/gasbk
gu      gudc/gubk           (Guam)
hi      hidc/hibk
ia      iandc/ianbk, iasdc/iasbk
id      iddc/idbk
il      ilcdc/ilcbk, ilndc/ilnbk, ilsdc/ilsbk
in      inndc/innbk, insdc/insbk
ks      ksdc/ksbk
ky      kyedc/kyebk, kywdc/kywbk
la      laedc/laebk, lamdc/lambk, lawdc/lawbk
ma      madc/mabk
md      mddc/mdbk
me      medc/mebk
mi      miedc/miebk, miwdc/miwbk
mn      mndc/mnbk
mo      moedc/moebk, mowdc/mowbk
ms      msndc/msnbk, mssdc/mssbk
mt      mtdc/mtbk
nc      ncedc/ncebk, ncmdc/ncmbk, ncwdc/ncwbk
nd      nddc/ndbk
ne      nedc/nebk
nh      nhdc/nhbk
nj      njdc/njbk
nm      nmdc/nmbk
nmi     nmidc                (Northern Mariana Islands; no bk court)
nv      nvdc/nvbk
ny      nyedc/nyebk, nyndc/nynbk, nysdc/nysbk, nywdc/nywbk
oh      ohndc/ohnbk, ohsdc/ohsbk
ok      okedc/okebk, okndc/oknbk, okwdc/okwbk
or      ordc/orbk
pa      paedc/paebk, pamdc/pambk, pawdc/pawbk
pr      prdc/prbk
ri      ridc/ribk
sc      scdc/scbk
sd      sddc/sdbk
tn      tnedc/tnebk, tnmdc/tnmbk, tnwdc/tnwbk
tx      txedc/txebk, txndc/txnbk, txsdc/txsbk, txwdc/txwbk
ut      utdc/utbk
va      vaedc/vaebk, vawdc/vawbk
vi      vidc/vibk
vt      vtdc/vtbk
wa      waedc/waebk, wawdc/wawbk
wi      wiedc/wiebk, wiwdc/wiwbk
wv      wvndc/wvnbk, wvsdc/wvsbk
wy      wydc/wybk
```

For full court names, login URLs, software versions, and per-court details, query the bundled JSON: `python3 scripts/lookup_court.py court <ID>`.

---

## Search regions (production)

Used in the PCL UI's "Region" filter to constrain searches geographically. Some are circuit-level codes (numeric), some are state-level (2-letter), some are subdivisions (3+ letters).

**Circuits:** `01`–`11`, `cafc` (Federal), `dcca` (D.C.).

**States and subdivisions** — most states have a top-level code (e.g., `tx`) and per-division codes (e.g., `txe`, `txn`, `txs`, `txw`):

```
al, alm, aln, als                ar, are, arw                   ca, cac, cae, can, cas
fl, flm, fln, fls                ga, gam, gan, gas              il, ilc, iln, ils
in, inn, ins                     ia, ian, ias                   ky, kye, kyw
la, lae, lam, law                mi, mie, miw                   ms, msn, mss
mo, moe, mow                     nc, nce, ncm, ncw              ny, nye, nyn, nys, nyw
oh, ohn, ohs                     ok, oke, okn, okw              pa, pae, pam, paw
tn, tne, tnm, tnw                tx, txe, txn, txs, txw         va, vae, vaw
wa, wae, waw                     wv, wvn, wvs                   wi, wie, wiw

Single-division states / territories: ak, az, co, ct, dc, de, gu, hi, id, ks, me,
md, ma, mn, mt, ne, nv, nh, nj, nm, nd, nmi, or, pr, ri, sc, sd, ut, vt, vi, wy

Specialty: cafc (Fed.), cofc (Fed. Claims), dcca (D.C. Cir.)
```

For QA the current list is at `https://qa-pcl.uscourts.gov/pcl/pages/courtInformation.jsf`.

---

## Bankruptcy chapters

`federalBankruptcyChapter` accepts these as `List[String]`:

| Chapter | Description |
|---|---|
| `7` | Liquidation — sale of debtor's nonexempt property and distribution of proceeds to creditors |
| `9` | Municipality reorganization (cities, towns, villages, counties, taxing districts, municipal utilities, school districts) |
| `11` | Reorganization, usually for corporations or partnerships; debtor proposes a plan to keep operating and pay creditors over time |
| `13` | Debt adjustment for individual with regular income; keep property, pay debts over 3–5 years |
| `15` | Ancillary and other cross-border cases (replaced Chapter 304 in 1997) |
| `304` | Replaced by Chapter 15 in 1997 (still usable for searches over old data) |

---

## Civil Nature of Suit (NOS) codes — district/civil

Three digits. Used in the cover sheet (JS-44) and indexed by PACER. Full list:

```
110  Insurance
120  Contract: Marine
130  Miller Act
140  Negotiable Instrument
150  Contract: Recovery/Enforcement
151  Contract: Recovery Medicare
152  Contract: Recovery Student Loan
153  Contract: Recovery Veteran Benefits
160  Stockholders Suits
190  Contract: Other
195  Contract Product Liability
196  Contract: Franchise

210  Condemnation
220  Real Property: Foreclosure
230  Rent Lease & Ejectment
240  Torts to Land
245  Tort Product Liability
290  Real Property: Other

310  Airplane
315  Airplane Product Liability
320  Assault Libel & Slander
330  Federal Employer's Liability
340  Marine
345  Marine Product Liability
350  Motor Vehicle
355  Motor Vehicle Product Liability
360  P.I.: Other
362  Personal Injury Medical Malpractice
365  Personal Injury Product Liability
367  Torts — P.I. — Health Care/Pharmaceutical Personal Injury/Product Liability
368  P.I.: Asbestos
370  Fraud or Truth-In-Lending
371  Truth in Lending
375  False Claims Act
380  Personal Property: Other
385  Prop. Damage Prod. Liability

400  State Reapportionment
410  Anti-Trust
422  Bankruptcy Appeal (801)
423  Bankruptcy Withdrawal
430  Banks and Banking
440  Civil Rights: Other
441  Civil Rights: Voting
442  Civil Rights: Jobs
443  Civil Rights: Accommodations
444  Civil Rights: Welfare
445  Civil Rights: Americans with Disabilities — Employment
446  Civil Rights: Americans with Disabilities — Other
448  Civil Rights: Education
450  Commerce ICC Rates, Etc.
460  Deportation
462  Naturalization Application
463  Habeas Corpus — Alien Detainee
465  Other Immigration Actions
470  Racketeer/Corrupt Organization
480  Consumer Credit
490  Cable/Satellite TV

510  Prisoner: Vacate Sentence
530  Habeas Corpus (General)
535  Death Penalty — Habeas Corpus
540  Mandamus & Other
550  Prisoner: Civil Rights
555  Habeas Corpus (Prison Condition)
560  Prisoner Petitions — Civil Detainee — Conditions of Confinement

610  Forfeit/Penalty: Agriculture
620  Forfeit/Penalty: Food and Drug
625  Drug Related Seizure of Property
630  Forfeit/Penalty: Liquor Laws
640  Forfeit/Penalty: R.R. & Truck
650  Forfeit/Penalty: Airline Regulations
660  Forfeit/Penalty: Occupational Safety
690  Forfeit/Penalty: Other

710  Labor: Fair Standards
720  Labor: Labor/Management Relations
730  Labor: Reporting/Disclosure
740  Labor: Railway Labor Act
751  Labor: Family and Medical Leave Act
790  Labor: Other
791  Labor: E.R.I.S.A.

810  Selective Service
820  Copyright
830  Patent
840  Trademark
850  Securities/Commodities
861  Social Security: HIA
862  Social Security: Black Lung
863  Social Security: DIWC/DIWW
864  Social Security: SSID Tit. XVI
865  Social Security: RSI Tax Suits
870  Taxes
871  Tax Suits: IRS — Third Party
875  Taxes: Customer Challenge
890  Other Statutory Actions
891  Agriculture Acts
892  Economic Stabilization Act
893  Environmental Matters
894  Energy Allocation Act
895  Freedom of Information Act
896  Other Statutes — Arbitration
899  Other Statutes — Administrative Procedure Act / Review of Agency Decision
900  Appeal of Fee Determination
950  Constitutional — State Statute
```

The official cover sheet code descriptions live at `https://www.uscourts.gov/sites/default/files/js_044_code_descriptions.pdf`.

> **Note on NOS 890 + Diversity (Jurisdiction 4):** Until CM/ECF Release 1.9 (Feb 2026), district CM/ECF rejected this combination. Release 1.9 explicitly allows it.

---

## Appellate Nature of Suit codes

Four digits. The leading digit encodes posture:

| Leading digit | Posture |
|---|---|
| `1` | USA is a plaintiff |
| `2` | USA is a defendant |
| `3` | Private lawsuit |
| `4` | Diversity |
| `5` | Local — state issue |

The remaining 3 digits mirror the civil NOS structure (e.g., `1830`, `2830`, `3830`, `4830` are all "Patent" with different postures).

Common appellate NOS values, organized by posture:

**1xxx — USA plaintiff**
```
1110 Insurance               1120 Marine Contract Actions       1130 Miller Act
1140 Negotiable Instruments  1150 Overpayments & Enforcement of Judgments
1151 Overpayments — Medicare 1152 Recovery — Defaulted Student Loans
1153 Recovery — Vet Benefits 1190 Other Contract Actions        1195 Contract Product Liability
1196 Franchise               1210 Land Condemnation             1220 Foreclosure
1230 Rent, Lease, Ejectment  1240 Torts to Land                 1245 Tort Product Liability
1290 Other Real Property     1340 Marine Personal Injury        1350 Motor Vehicle
1360 Other Personal Injury   1370 Other Fraud                   1371 Truth in Lending
1380 Other Personal Property 1385 Property Damage — Product Liability
1410 Antitrust               1422 Bankruptcy Appeals 28 USC 158 1423 Bankruptcy Withdraw 28 USC 157
1430 Banks and Banking       1440 Other Civil Rights            1441 Civil Rights Voting
1442 Civil Rights Jobs       1443 Civil Rights Accommodations   1444 Civil Rights Welfare
1445 ADA — Employment        1446 ADA — Other                   1450 Interstate Commerce
1470 Civil RICO              1480 Consumer Credit               1490 Cable/Satellite TV
1610 Agricultural Acts       1620 Food and Drug Acts            1625 Drug Related Seizure of Property
1630 Liquor Laws             1640 Railroad and Trucks           1650 Airline Regulations
1660 Occupational Safety/Health  1690 Other Forfeiture/Penalty
1710 Fair Labor Standards    1720 Labor/Management Relations    1730 Report & Disclosure
1740 Railway Labor Act       1790 Other Labor Litigation        1791 Employee Retirement
1830 Patent                  1840 Trademark                     1850 Securities/Commodities/Exchange
1862 Black Lung              1863 DIWC/DIWW                     1870 Tax Suits
1871 IRS 3rd Party Suits     1890 Other Statutory Actions       1891 Agricultural Acts
1892 Economic Stabilization  1893 Environmental Matters         1894 Energy Allocation Act
1950 Constitutionality of State Statutes  1990 Other            1999 Miscellaneous
```

**2xxx — USA defendant** (parallel structure, same trailing 3 digits as 1xxx; e.g., `2830` Patent — USA defendant). Examples seen in source data: `2110`, `2120`, `2130`, `2140`, `2150`, `2151`, `2152`, `2153`, `2190`, `2195`, `2196`, `2210`, `2220`, `2230`.

**3xxx — private lawsuit** (parallel structure). E.g., `3830` Patent — private.

**4xxx — diversity** (parallel structure). Examples: `4441`, `4442`, `4443`, `4444`, `4445`, `4446`, `4470`, `4480`, `4490`, `4555`, `4950`, `4990`, `4999`.

**5xxx — local/state issue.** Examples: `5535` Habeas Corpus — Death Penalty; `5990` Other; `5992` Local Jurisdictional Appeal.

Don't hand-roll appellate NOS codes — when the user wants to filter, ask which posture they intend, then look up the trailing 3 digits in the civil NOS list.

---

## Common case types (`caseType` codes)

Case-type codes are **assigned by individual courts**, so meanings vary court-to-court. The PCL API accepts up to 6 characters per code. The most commonly seen values across the system:

```
1453c   bkp     dcrim   ml      po      tp
158d    cafc    dm      mp      pr      usc
2255    civil   dp      mr      prici   usp
23f     cm      dpw     ms      prsw    vv
ag      cr      hc      msop    prswo   xc
agen    crim    hc.st   mv      prus    
agpet   ct      img     ncrim   pt      
ap      cv      ins     ohndca  r5.dc   
bail    cv.pr   mand    op      rj      
bap     cv.us   mc      opus    rvw     
bk      cvpri   md      other   rvw.i   
bkcy    cvrgt   misc    pcd     stp     
bkd     cvus    mj      pcf     tax     
```

Most-used / most-recognizable: `cv` (civil), `cr` (criminal), `bk` (bankruptcy), `ap` (appeal/adversary in bankruptcy), `mj` (magistrate), `md` (multidistrict), `mc` (miscellaneous case), `misc` (miscellaneous), `tax` (tax court matter), `mdl` (jurisdiction-level shorthand for JPML).

If a user reports an unfamiliar case type code, use `python3 scripts/lookup_court.py court <courtId>` to see what's at the relevant court — the JSON's `flags` array often hints at code conventions, but the authoritative source is the court's local rules.

---

## Per-court bankruptcy/case flags

Each court maintains its own set of flag codes that can be applied to a case (e.g., `CLOSED`, `DISMISSED`, `Subchapter_V`, `MEANSYES`, `IFP`, `LEAD`, `Repeat-AK`). These appear on docket reports and case headers. The bundled `references/court-cmecf-lookup-data.json` carries the full flag-translation table for each court.

To translate a flag:

```bash
# Get the translation at a specific court:
python3 scripts/lookup_court.py flag CLOSED txnbk

# See every translation across courts (some flags differ):
python3 scripts/lookup_court.py flag MEANSYES
```

A representative set of common bankruptcy flag codes (translations per court but the labels are usually consistent):

| Flag | Typical meaning |
|---|---|
| `CLOSED` | Case Closed |
| `DISMISSED` | Case Dismissed |
| `REOPENED` | Reopened Case |
| `LEAD` | Lead Case |
| `Consolidated` | Consolidated Case |
| `JointlyAdministered` | Jointly Administered Case |
| `Subchapter_V` | Chapter 11, Subchapter V |
| `MEANSYES` / `MEANSNO` / `MEANSU` | Means test result (presumption / no presumption / unknown) |
| `707(b)` | Presumption of Abuse under 707(b) — Do Not Discharge |
| `IFP` | IFP fee Waived |
| `IFPMotion` | IFP Motion Pending |
| `JuryDemand` | Jury Demand Filed |
| `APPEAL` | Appeal Filed |
| `DirApl` | Direct Appeal in Circuit Court — Do Not Discharge |
| `OPS` | Case Opened Pro Se |
| `Involuntary` | Involuntary Petition |
| `Efiled` | Case Filed Electronically |
| `Repeat-AK` / `RepeatPACER` | Prior BK filing within this court / identified by PCL |
| `BARDEBTOR` / `PRIORBAR` | Barred Debtor / Debtor Barred in Prior Filing |
| `707(b)` | Presumption of Abuse |

Don't assume a flag means the same thing across courts — always look up at the specific court when accuracy matters.

---

## PCL API response codes (REST)

| HTTP | When you see it |
|---|---|
| `200` | Search succeeded; results in body |
| `204` | Successful DELETE of a batch job (no body) |
| `400` | Malformed request, invalid argument, "Report Running" exception |
| `401` | Missing/expired `X-NEXT-GEN-CSO` — re-authenticate |
| `404` | Report ID not found |
| `406` | Validation exception — invalid search field/value |
| `429` | Rate-limited — back off |
| `500` | Server error / report failed |
