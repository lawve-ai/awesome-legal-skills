# Transfer assessment worksheet

Sources: the codes and citations of `transfer-rules.md` (LAW.29, TFR.1–TFR.7, LAW.8, LAW.15, IR.17, IR.33(5)(g)). The worksheet adds no requirement of its own.
Written for this skill; not SDAIA's text. The worksheet and its status marks are this skill's method, not a form prescribed by the Law or SDAIA, and they are not SDAIA's risk assessment template.

## Status marks [Skill method]

| Mark | Meaning |
|---|---|
| Evidenced | The user has named a document, decision or fact that shows the point (say which). The skill has not verified it. |
| Not evidenced | The user says it is not met, or has nothing to show for it. |
| Unknown | Not known yet, or the texts are unclear on it. Say who could answer. |
| Not applicable | The point does not arise on the facts given (say why). |

Never use "met", "lawful", "compliant" or "adequate" as a mark. Checking whether an agreement is stated to contain a required point is allowed; drafting, completing, approving or judging the adequacy of clauses is not.

## Template

One worksheet per transfer flow: one recipient, one country, one purpose. Categories and counts only; never real personal data.

```markdown
## Transfer assessment worksheet: <flow name>
Controller: <name> · Public entity: <yes/no> · Prepared: <date> · Status: Draft

### Flow
| Field | Entry |
|---|---|
| Recipient and role (processor, group company, other controller, public body) | |
| Country, or international organisation, city or zone | |
| Transfer or disclosure; how (hosting, remote access, export, API) | |
| Data categories (mark Sensitive / Credit); data subjects; approximate number | |
| Frequency and duration (one-off, limited period, continuous) | |
| Onward recipients and their countries | |

### Purpose (LAW.29(1), TFR.2)
| Code | Purpose | Status | Evidence or what is missing |
|---|---|---|---|
| P1–P6 | <the one claimed> | | |

### Conditions (LAW.29(2))
| Code | Condition | Status | Evidence or what is missing |
|---|---|---|---|
| K1 | No prejudice to national security or the Kingdom's vital interests | | |
| K2 | Adequate level of protection: on SDAIA's current published list? (date checked, by whom) | | |
| K3 | Minimum personal data needed | | |
| — | Extreme necessity relied on instead (LAW.29(3))? | | |

### Exemption and appropriate safeguards (TFR.4)
| Point | Status | Evidence or what is missing |
|---|---|---|
| Exemption case claimed (E1–E5), and which condition (K2, K3) it replaces | | |
| Safeguard the case requires, as TFR.4(2) words it | | |
| Sensitive data excluded where the case requires it | | |
| The user has evidence that the safeguards are stated to cover data subjects' rights, including complaint to SDAIA and compensation (TFR.4(3)): yes / no / unknown. Not a judgement of their legal adequacy | | |
| Safeguards implemented in practice (TFR.6(1)(a)) | | |

### Onward transfers and processors (TFR.5, LAW.8, IR.17)
| Point | Status | Evidence or what is missing |
|---|---|---|
| Processing agreement is stated to say whether the processor is subject to other countries' laws, and the effect (IR.17(1)(e)) | | |
| Sub-processors and other recipients identified (IR.17(1)(g)) and accepted (IR.17(5)(c)) | | |
| Each onward recipient assessed as a further transfer | | |

### Transfer risk assessment (TFR.7)
Required: <yes: TFR.7(1)(a) / yes: TFR.7(1)(b) / not on the facts given (facts relied on) / unknown>
| Code | Element | Status | Evidence or what is missing |
|---|---|---|---|
| X1–X6 | | | |

### Recording (LAW.31(5), IR.33(5)(g), LAW.13(4))
| Point | Status |
|---|---|
| Transfer entered in the record of processing with legal basis and recipients | |
| Data subjects told at collection that data may go outside the Kingdom | |

### Gaps
1. <point> — <what is missing> — <who could answer>

### Questions for the qualified reviewer
1. <question, with the article and, where relevant, the English/Arabic difference>

### Pending draft (not in force)
<only if relevant>

### Updated processing activity card
<only if facts changed; changed fields marked "(changed)">

> Draft for review by a qualified person. Not legal advice and not SDAIA's position. This tool is independent of SDAIA and NDMO and is not affiliated with or endorsed by them.
```

## Arabic labels

Terms from the official Arabic text are given with their source. Labels marked † are the skill's own plain formal Arabic, not terms from the official text. The status marks, "Questions for the qualified reviewer" and "The texts used here do not say" are in `pdpl-basics.md` (Fixed Arabic lines).

| English | Arabic | Source |
|---|---|---|
| Transfer assessment worksheet | ورقة عمل تقويم نقل البيانات الشخصية إلى خارج المملكة † | |
| Transfer · Disclosure | النقل · الإفصاح | LAW.1(8)–(9) |
| Party outside the Kingdom | جهة خارج المملكة | LAW.29(1) |
| Purpose | الغرض | LAW.29(1) |
| Conditions | الشروط | LAW.29(2) |
| Adequate level of protection for personal data | مستوى مناسب لحماية البيانات الشخصية | LAW.29(2)(b) |
| Minimum personal data needed | الحد الأدنى من البيانات الشخصية الذي تدعو الحاجة إليه | LAW.29(2)(c) |
| Cases of extreme necessity | حالات الضرورة القصوى | LAW.29(3) |
| Appropriate safeguards | الضمانات المناسبة | TFR.1(2) |
| Standard contractual clauses | البنود التعاقدية القياسية | TFR.1(4) |
| Binding common rules | القواعد المشتركة الملزمة | TFR.1(5) |
| Certificate of accreditation | شهادة الاعتماد | TFR.4(1)(c) |
| Exemption · revocation of exemption | الإعفاء · العدول عن الإعفاء | TFR.4, TFR.6 |
| Onward transfer of personal data | النقل اللاحق للبيانات الشخصية | TFR.5 |
| Transfer risk assessment | تقويم مخاطر نقل البيانات الشخصية أو الإفصاح عنها لجهة خارج المملكة | TFR.7 |
| Legal basis | المسوغ النظامي | TFR.7(2)(a) |
| Flow | مسار النقل † | |
| Recording | التوثيق في السجلات † | |

Fixed lines, to use as written:
- No decision on lawfulness or adequacy: «لا تقرر هذه الأداة مشروعية النقل أو عدمها، ولا تحدد الدول أو المنظمات التي يتوافر لديها مستوى مناسب لحماية البيانات الشخصية؛ ويُرجع في ذلك إلى القائمة التي تنشرها الجهة المختصة في موقعها الرسمي وإلى مراجعة شخص مؤهل.» †
- No drafting or approval of safeguards: «لا تُعِدّ هذه الأداة البنود التعاقدية القياسية أو القواعد المشتركة الملزمة ولا تستكملها ولا تعتمدها ولا تقيّم كفايتها النظامية، وإنما تبيّن ما إذا كان المستند المقدَّم ينص على النقاط التي تتطلبها النصوص النظامية.» †
