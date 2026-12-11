# Impact assessment: minimum elements and template

Sources: Implementing Regulation of the PDPL (PDF of July 2025), Art. 25(2)–(4) (EN pp. 17–18, AR p. 15); Personal Data Protection Law, Arts. 5, 6, 10, 11 and 29 (EN pp. 4–6 and 11, AR pp. 4–6 and 11).
Paraphrased for this skill; not SDAIA's text. The template layout is this skill's; the required elements come from IR.25(2).

## Minimum elements (IR.25(2))

| Code | Element | Arabic heading (from the official text) | Source |
|---|---|---|---|
| E1 | Purpose of the processing and its legal basis | الغرض من المعالجة والمسوغ النظامي لها | IR.25(2)(a) |
| E2 | Nature of the processing; types and sources of personal data; entities to which data will be disclosed | وصف لطبيعة المعالجة | IR.25(2)(b) |
| E3 | Scope: type of personal data and geographical scope | وصف لنطاق المعالجة | IR.25(2)(c) |
| E4 | Context: relationship between data subjects, the controller and processors, and other relevant circumstances | وصف لسياق المعالجة | IR.25(2)(d) |
| E5 | Necessity and proportionality of measures so that only the minimum personal data is processed | ضرورة وتناسب التدابير المتبعة | IR.25(2)(e) |
| E6 | Impact: severity (material and moral) and likelihood of negative effects on data subjects, including psychological, social, physical or financial | الآثار المترتبة على المعالجة | IR.25(2)(f) |
| E7 | Measures to prevent or mitigate the risks | التدابير التي ستتخذ لمنع المخاطر والحد منها | IR.25(2)(g) |
| E8 | Suitability of the planned measures to avoid the identified risks | مدى ملاءمة التدابير المتبعة لتفادي المخاطر المحددة | IR.25(2)(h) |

After the assessment (law):
- Give a copy to any processor acting for the controller on that processing (IR.25(3)).
- If the assessment shows the processing would harm data subjects' privacy, address the causes and assess again (IR.25(4)).

## Template

```markdown
# Impact assessment: <processing / product / service>
Controller: <name> · Public entity: <yes/no> · Version: <n> · Date: <date> · Status: Draft
Assessment type: <Required — triggers T.. (IR.25(1)(x)) | Voluntary — no IR.25(1) trigger on the facts given>

## 1. Purpose and legal basis — IR.25(2)(a)
Purpose(s):
Legal basis: <consent LAW.5 / LAW.6(n) / LAW.10(n)> — check result:
## 2. Nature of the processing — IR.25(2)(b)
Operations and systems; data types; sources; recipients and processors:
## 3. Scope — IR.25(2)(c)
Data types (mark sensitive); number of data subjects; geographical scope (including any place outside the Kingdom):
## 4. Context — IR.25(2)(d)
Relationship with data subjects (employees, patients, minors, citizens...); expectations; power imbalance; processors:
## 5. Necessity and proportionality — IR.25(2)(e)
Why each data item is needed; what was removed; retention; less intrusive alternatives considered:
## 6. Risk register — IR.25(2)(f)
<table from risk-method.md>
## 7. Measures — IR.25(2)(g)
<measure, owner, due date, risk(s) addressed>
## 8. Suitability of measures and residual risk — IR.25(2)(h)
<residual risk per risk; whether acceptable; if harm to privacy remains, IR.25(4) applies>
## 9. Related assessments
Legitimate interest assessment (IR.16(3)): <needed / not needed / not available to public entities>
Transfer risk assessment (TFR.7): <needed / not needed / to check>
## 10. Distribution and review
Copy to processors (IR.25(3)): <list>
Review date / review triggers:
## 11. Sign-off
| Role | Name | Decision | Date |
|---|---|---|---|
| Assessor | | | |
| DPO (if appointed; IR.32(3)(b)) | | | |
| Process or system owner | | | |
| Accountable executive (accepts residual risk) | | | |
## Open points and missing facts
```

The sign-off roles are a suggestion; the texts do not prescribe who signs.
