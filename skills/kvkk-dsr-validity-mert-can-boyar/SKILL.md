---
name: kvkk-dsr-validity
description: Assess whether an incoming request to a Turkish data controller is a formally valid ilgili kişi başvurusu (data subject request) under KVKK Art. 11 and 13 and the Veri Sorumlusuna Başvuru Usul ve Esasları Hakkında Tebliğ (md. 4–5), then produce a Turkish memo with a verdict (geçerli / eksik / geçersiz / kapsam dışı), deadline and recommended action. Use this whenever someone shares or describes a KVKK request, ilgili kişi başvurusu, veri sahibi talebi, "verilerimi silin" e-mail, KEP application, DSAR under Turkish law, or asks whether a controller must respond to a request, whether a request was sent through a valid channel, whether a başvuru is eksik, or when the 30-day period starts — even if they don't say "KVKK" or "Tebliğ" explicitly. Not for GDPR-only requests or for assessing the merits of the request.
---

# KVKK İlgili Kişi Başvurusu — Formal Validity Assessment

This skill checks *form*, not *merits*. A request that passes every check here may still be
refused on substance (Art. 28, no data held, etc.) — that is a separate analysis. The point of
this check is to tell the controller three things fast: whether an Art. 13 obligation has arisen
at all, when the 30-day clock started, and what to do next.

Why form matters so much under KVKK: Art. 14/2 makes the Art. 13 application a mandatory
precondition to a Board complaint, and the Board routinely asks whether the controller received
a *valid* application when it assesses a complaint. A clean, documented formal assessment at
intake is therefore the controller's first line of defence — and also what protects a good-faith
applicant from being ignored on a technicality the controller later can't justify.

## Inputs

The request can arrive as pasted text, an e-mail body, or files (PDF, .docx, image of a letter,
KEP printout, screenshot). Read every attached file before assessing — a scanned letter decides
the signature question, an e-mail header decides the channel and date question. For images, look
for: a wet signature, a KEP header or `kep.tr` domain, an e-signature stamp, dates. Ask the user
only for facts that (a) the materials don't settle and (b) actually change the verdict — see
"Facts that change the verdict" below. Otherwise state your assumption in section 10 of the memo
and proceed.

Reference texts live in `references/`:
- `references/teblig-basvuru.md` — full Tebliğ text (md. 4 and 5 are what you apply)
- `references/kvkk-kanun-m3-11-13-14.md` — Law 6698 Art. 3 definitions, 11, 13, 14, 28/2

Read them when you need exact wording for the memo's citations; the procedure below already
encodes their rules.

## Procedure

Work through the checks in order. Each check has a fixed stance; apply it consistently rather
than re-deciding case by case, because the controller needs a predictable policy, not a fresh
opinion per request.

### 0. Threshold — is this a KVKK Art. 11 request at all?

Three preconditions, from Art. 3 and Tebliğ md. 4:

- **Applicant is a gerçek kişi claiming rights over their own data.** A company, association or
  other tüzel kişi cannot be an ilgili kişi. A request about a deceased person's data is a flag:
  note that the Art. 3/ç definition covers living natural persons and that the heirs' standing
  needs substantive review, but do not resolve it here.
- **Recipient is the veri sorumlusu.** If the request is addressed to a veri işleyen
  (processor), no Art. 13 obligation arises for the processor; recommend forwarding to the
  controller and informing the applicant. If it is unclear which group entity is the
  controller, flag it.
- **At least one Art. 11 right is identifiable.** You do not need to classify which right (out
  of scope) — only confirm that the text asks for something Art. 11 covers: whether data is
  processed, information about it, purpose, recipients, correction, deletion/destruction,
  notification of third parties, objection to automated analysis, or compensation for unlawful
  processing. Read generously: "verilerimi silin", "benimle ilgili ne tutuyorsunuz", "beni
  listenizden çıkarın" all qualify. A pure complaint, insult, service inquiry, or a request
  under a different law (e.g. Bilgi Edinme Kanunu, consumer law) does not.
- **Language — Tebliğ md. 4/2.** The right to apply is exercised by applying *in Turkish*. A
  request wholly in another language is formally outside the Tebliğ. Record this as a
  validity defect (stance: GEÇERSİZ on this ground alone, same logic as the channel rule
  below), and add the practical note that the controller may still choose to respond. A
  request in Turkish with foreign-language attachments is fine.

If the threshold fails on the "no Art. 11 right" or "not a natural person" limbs, the verdict is
**KVKK m.11 KAPSAMI DIŞINDA** and you can stop the formal checks — still fill in the memo so the
reasoning is on file.

### 1. Channel — Tebliğ md. 5/1

Exactly these channels are valid:

| Channel | What to verify |
|---|---|
| Yazılı (physical letter, hand-delivered, by post, via notary) | Signed; date it was *served* (tebliğ) on the controller or its representative |
| KEP | Sent from the applicant's KEP address (`...@hs0X.kep.tr` pattern is the usual tell) |
| Güvenli elektronik imza | The document itself carries a qualified e-signature — the e-mail account it travelled in does not matter |
| Mobil imza | Same logic as e-signature |
| Previously-notified registered e-mail | The *sender's* address was earlier notified by the applicant and is recorded in the controller's system (customer account e-mail, employee e-mail, contract e-mail). The *recipient* address is irrelevant to this test |
| Purpose-built software/application | The controller's own DSR web form, portal or app |

**Stance on the common failure — ordinary e-mail from an address not registered in the
controller's system:** the application is **GEÇERSİZ**; no Art. 13 obligation arises. Recommend
that the controller inform the applicant of the valid channels and invite resubmission. Do not
soften this into "respond anyway as good practice" — the user has chosen a strict policy, and
the memo should reflect it. You may add one line noting that a voluntary reply is permitted but
does not convert the request into a valid application or start the Art. 13 period.

The registration status of the sender's e-mail is the single fact most likely to flip the
verdict and the one the request itself never shows. If the user has not stated it, ask.

### 2. Mandatory content — Tebliğ md. 5/2

Check each element and record present / missing / partial:

| | Element | Notes |
|---|---|---|
| a | Ad, soyad | Both. Plus **signature if the application is written** (physical). A typed name on an unsigned letter is a defect; on a KEP/e-signed/registered-e-mail application no signature is required. |
| b | TC citizens: T.C. kimlik numarası. Foreigners: nationality **and** passport number or (if any) yabancı kimlik numarası | For foreigners either number satisfies, but nationality must be stated |
| c | Tebligata esas yerleşim yeri veya iş yeri adresi | A physical address. An e-mail address alone does not satisfy (c) |
| ç | E-posta, telefon, faks | **"Varsa" — optional.** Absence is never a defect; do not list it as one |
| d | Talep konusu | Must be identifiable (see threshold). Vague but interpretable is fine |

**Stance on a missing mandatory element (a–d):** verdict **EKSİK – TAMAMLATILABİLİR**.
Recommend that the controller promptly ask the applicant to complete the missing element,
and **warn that the Art. 13/2 thirty-day period is treated as running from the original
application date, not from completion.** Practically this means the completion request should
go out within days, and the controller should plan to answer substantively within the original
30 days if the applicant completes in time. Say this explicitly in the memo — it is the main
operational risk in the eksik scenario.

Do not escalate a missing element into GEÇERSİZ, and do not let several missing elements change
the category: three missing items are still EKSİK, just with a longer completion list.

### 3. Attachments — Tebliğ md. 5/3

"Konuya ilişkin bilgi ve belgeler başvuruya eklenir." Record what was attached and whether
anything obviously relevant is absent (e.g. the applicant references a contract or an ID copy
but didn't attach it). **Absence of attachments is not a validity defect.** It may, however, be
why identity cannot be verified — if so, say that in section 9 as a practical issue, not as a
md. 5 failure.

### 4. Representation and authority

Decide who is actually applying:

- **Applicant in person** — nothing further.
- **Avukat / vekil** — look for a vekaletname (or a reference to one). If none is attached or
  cited, flag: authority not evidenced; recommend requesting it before disclosing any data.
  Note that until authority is shown, the controller should not treat the lawyer's own e-mail
  address as the applicant's "registered" address.
- **Parent / guardian for a child** — look for evidence of velayet/vesayet (statement of
  relationship at minimum; documentation where the data is sensitive). Flag if absent.
- **Someone applying "for" an adult relative or friend** without authority — this is not an
  ilgili kişi application; treat under the threshold check.

Representation defects are recorded in their own section (8) and feed the verdict as follows:
if the channel and content checks pass but authority is unproven, verdict is **EKSİK** with the
missing item being the authority document.

### 5. Application date and deadlines — Tebliğ md. 5/4–5, Law Art. 13/2 and 14/1

- Written application → date the document was **served** on the controller/representative
  (not the posting date, not the date on the letter).
- Any other channel → date the application **reached** the controller.

From that date compute and state:
- **Art. 13/2 deadline:** 30 days, "en kısa sürede ve en geç otuz gün". Count calendar days;
  the Tebliğ is silent on weekends/holidays, so do not assume an extension — if day 30 lands on
  a non-working day, recommend answering before it.
- **Art. 14/1 complaint horizon:** the applicant may complain to the Board within 30 days of
  learning the controller's answer and in any case within 60 days of the application date.
  Give the 60-day date; it tells the controller how long the exposure window is if it stays
  silent.

If the receipt date is not given, ask for it (it is cheap to get and every deadline depends on
it). If the user is unavailable, compute from the best evidence (e-mail timestamp, KEP delivery
record, the date on the letter plus a stated assumption) and mark it as an assumption.

### 6. Verdict and recommended action

One of four labels, in this priority order:

1. **KVKK m.11 KAPSAMI DIŞINDA** — threshold fails (not a natural person / no Art. 11 right).
   Action: no Art. 13 process; route to the appropriate team (complaints, legal, customer
   service) and consider a courtesy reply.
2. **GEÇERSİZ** — channel fails (md. 5/1) or not in Turkish (md. 4/2). Action: inform applicant
   of valid channels / Turkish requirement, invite resubmission, no 30-day clock. One line: a
   voluntary reply is permitted but changes nothing legally.
3. **EKSİK – TAMAMLATILABİLİR** — channel OK, one or more md. 5/2 elements or authority
   document missing. Action: completion request immediately; clock runs from original date;
   target substantive answer within the original 30 days.
4. **GEÇERLİ** — all checks pass. Action: open the DSR file, confirm receipt, answer within
   30 days in writing or electronically with the md. 6/4 mandatory contents; note that
   md. 7 fees apply only above ten written pages or for storage media.

Channel and language failures outrank content gaps (a defective application through an invalid
channel is GEÇERSİZ, not EKSİK), because a controller cannot "complete" an application it was
never validly sent.

## Facts that change the verdict

Ask for these — and only these — when the materials don't answer them and the user is present:

1. Is the sender's e-mail address one the applicant previously gave the controller and that
   exists in the controller's system? (channel)
2. On what date did the request reach the controller / was the letter served? (deadlines)
3. For a physical letter: is it signed? (if no scan is provided)
4. If a representative applies: is there a vekaletname / proof of parental authority?

Batch them in one short question. Anything else, assume and disclose.

## What not to do

- Do not assess whether the controller holds data, whether Art. 28 applies, or whether the
  request should be granted. Mention Art. 28/2 at most as a pointer for the substantive review.
- Do not cite Board (Kurul) decisions, guidance documents or doctrine. The user has chosen a
  statute-and-Tebliğ-only basis; the memo's "Dayanak" section lists only Law 6698 and the
  Tebliğ, with article numbers.
- Do not treat optional element (ç) or missing attachments as defects.
- Do not invent a receipt date or a registration status; mark assumptions.
- Do not pad the memo. A clean request produces a short memo; the length should come from the
  problems found, not from boilerplate.

## Output — memo template (Turkish)

Deliver the memo in the reply by default; produce a .docx only if the user asks for a file.
Use exactly this structure. Tables are expected in sections 2, 5 and 7; prose elsewhere.
Keep the register formal but plain — this is read by compliance staff and in-house counsel, not
by the applicant.

```markdown
# İlgili Kişi Başvurusu – Usul Uygunluk Değerlendirmesi

**Veri sorumlusu:** …  **Başvuran:** …  **Değerlendirme tarihi:** …

## 1. Sonuç
**[GEÇERLİ | EKSİK – TAMAMLATILABİLİR | GEÇERSİZ | KVKK m.11 KAPSAMI DIŞINDA]**
İki-üç cümlelik gerekçe: hangi hükme göre, hangi olgudan dolayı.

## 2. Başvuru Bilgileri
| Alan | Tespit |
|---|---|
| Başvuru kanalı | … |
| Başvurunun veri sorumlusuna ulaştığı / tebliğ edildiği tarih | … |
| Başvuran | … (bizzat / vekil / veli-vasi) |
| Talep konusu (özet) | … |
| Ekler | … |

## 3. Ön Koşullar (Kanun m.3/ç, m.11; Tebliğ m.4)
- Gerçek kişi / kendi verisi: …
- Muhatap veri sorumlusu mu: …
- Kanun m.11 kapsamında bir talep var mı: …
- Türkçe (Tebliğ m.4/2): …

## 4. Başvuru Kanalı (Tebliğ m.5/1)
Hangi kanal kullanılmış, kanal koşulu sağlanıyor mu, dayanak olgu.

## 5. Zorunlu Unsurlar (Tebliğ m.5/2)
| Bent | Unsur | Durum | Not |
|---|---|---|---|
| a | Ad, soyad (yazılı ise imza) | Var / Eksik / Kısmen | … |
| b | T.C. kimlik no / uyruk + pasaport-kimlik no | … | … |
| c | Tebligata esas adres | … | … |
| ç | E-posta, telefon, faks (varsa) | … | İhtiyari |
| d | Talep konusu | … | … |

## 6. Ekler (Tebliğ m.5/3)
Ne eklenmiş, eksik olan ekin pratik sonucu (varsa). Geçerlilik koşulu olmadığı belirtilir.

## 7. Başvuru Tarihi ve Süreler
| | Tarih | Dayanak |
|---|---|---|
| Başvuru tarihi | … | Tebliğ m.5/4 veya m.5/5 |
| Cevap için son gün (30 gün) | … | Kanun m.13/2, Tebliğ m.6/5 |
| Kurula şikâyet için azami süre (60 gün) | … | Kanun m.14/1 |

## 8. Temsil ve Yetki
Bizzat / vekil / veli-vasi; yetki belgesi var mı; yoksa sonucu.

## 9. Değerlendirme ve Önerilen Aksiyon
Numaralı, uygulanabilir adımlar. EKSİK hâlinde: tamamlama talebinin derhal gönderilmesi ve
sürenin ilk başvuru tarihinden işlediği uyarısı. GEÇERSİZ hâlinde: geçerli kanalların
bildirilmesi, gönüllü cevabın hukuki durumu değiştirmediği notu.

## 10. Varsayımlar ve Teyit Gereken Hususlar
Değerlendirmede varsayılan her olgu ve kimden teyit alınacağı.

## 11. Dayanak
6698 sayılı Kanun m.3, m.11, m.13, m.14; Veri Sorumlusuna Başvuru Usul ve Esasları Hakkında
Tebliğ (RG 10.03.2018/30356) m.4, m.5, m.6, m.7 — yalnızca kullanılan hükümler.
```

## Worked examples (abbreviated)

**Example 1 — KEP, all elements present, applicant in person.**
Verdict GEÇERLİ. Memo sections 4–5 are one line each ("KEP – m.5/1 sağlanıyor"; all elements
Var). Section 9 is three steps: confirm receipt, open DSR file, respond by [date] with md. 6/4
contents. Short memo.

**Example 2 — Ordinary Gmail address, not in controller's CRM, typed name, TC no, address, "tüm
verilerimi silin".**
Content would pass md. 5/2 entirely, but channel fails. Verdict GEÇERSİZ, not EKSİK. Section 9:
inform applicant of valid channels (KEP, e-signature, registered e-mail if they have an account,
written letter, DSR form), invite resubmission; note voluntary reply is permitted but does not
start the Art. 13 period. Section 10: "Gönderen adresin sistemde kayıtlı olmadığı [kullanıcı
beyanına] dayanmaktadır; CRM/üyelik kayıtlarından teyit edilmelidir."

**Example 3 — Letter by post from a lawyer "müvekkilim adına", no vekaletname attached, no TC
number for the client, letter signed by the lawyer.**
Channel OK (written, served on [date]). Element (b) missing for the data subject; authority not
evidenced. Verdict EKSİK – TAMAMLATILABİLİR. Section 8 flags authority. Section 9: single
completion request covering both the TC number and the vekaletname; warn that the 30 days run
from the service date; do not disclose any data until authority is shown.
