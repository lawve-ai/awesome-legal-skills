# EDPB examples: which case looks like yours

Source: EDPB Guidelines 01/2021 on examples regarding personal data breach
notification, version 2.0 (the 18 cases). Outcomes and paragraph numbers below
were taken from the official text on 21 December 2026; the outcome table was
compared with the "Actions necessary" boxes of the text by script.

**Use a case as an analogy, never as a rule.** The EDPB says the examples are
fictitious and that "modification of the circumstances" can change the levels of
risk (para. 14). Say which facts match, which differ, and what the difference does.
Documentation is needed in every case, also when nothing is notified (para. 15).
No case here is a legal finding about your breach.

## Contents
1. Outcome table (all 18)
2. Which case fits (index by situation)
3. The cases: ransomware 01-04, exfiltration 05-07, insider and human error 08-09,
   lost or stolen devices 10-12, wrong post or e-mail 13-16, social engineering 17-18
4. How to cite a case in the result file

## 1. Outcome table

"SA" = notify the supervisory authority (Art. 33). "People" = tell the people
affected (Art. 34). Every case: document (Art. 33(5)).

| Case | Short name | SA | People |
|---|---|---|---|
| 01 | Ransomware, good backup, no exfiltration | no | no |
| 02 | Ransomware, no backup | yes | no |
| 03 | Ransomware in a hospital, backup, no exfiltration | yes | yes |
| 04 | Ransomware, no backup, exfiltration | yes | yes |
| 05 | Job application data taken from a website | yes | yes |
| 06 | Hashed passwords taken from a website | no | no |
| 07 | Credential stuffing at a bank | yes | yes |
| 08 | Employee copies business data | yes | no |
| 09 | E-mailed to a trusted third party (insurance agent) | no | no |
| 10 | Stolen encrypted tablets | no | no |
| 11 | Stolen unencrypted laptop | yes | yes |
| 12 | Stolen paper log book, sensitive data | yes | yes |
| 13 | Two customers' packing bills swapped | no | no |
| 14 | Highly confidential data e-mailed to >60,000 | yes | yes |
| 15 | Course list e-mailed to former participants | no | no |
| 16 | Two letters in one envelope | yes | no |
| 17 | Identity theft at a contact centre | yes | yes |
| 18 | E-mail forwarding rules in a hypermarket | yes | yes |

## 2. Which case fits

- Ransomware or other encryption of your systems: 01 to 04. Ask three things: is
  there a working backup, did data leave (exfiltration), are the data sensitive.
- Someone took data from a web page or a login: 05 (forms with personal data),
  06 (passwords, hashed), 07 (many logins tried with leaked passwords).
- A person inside took data, or saw what they should not: 08 (took on purpose),
  09 (saw by mistake, bound by secrecy, deleted).
- Device or paper lost or stolen: 10 (encrypted, strong password, wipe), 11 (not
  encrypted), 12 (paper, sensitive).
- Wrong recipient, by post or by e-mail. By e-mail: 09 (an insurance agent bound by
  secrecy got an Excel file with faulty settings, deleted it, confirmed in writing),
  14 (a document with the data of more than 60,000 jobseekers attached to a mass
  e-mail), 15 (a list sent by e-mail to former participants). By post: 13 (little
  data), 16 (two letters in one envelope, machine error). An e-mail sent to the wrong
  person **is** covered by 09, 14 and 15; they are still analogies, so say what matches
  and what differs (number of people, kind of data, recall possible or not, reaction).
- Someone talked their way into an account or mailbox: 17 (customer service
  fooled), 18 (mail rules set by an attacker).

## 3. The cases

Paragraph numbers are those of the EDPB text.

### Ransomware (01 to 04)

**01. Small manufacturer, ransomware, good backup, no exfiltration.** Few dozen
people; encryption at rest, key safe; logs show no data left; backup restored in
hours. Outcome: document only. Reason: no loss of confidentiality, availability back
in hours, unlikely to result in a risk (paras 17 to 25, 25). Changes it: no backup or
signs of exfiltration moves it towards 02 to 04.

**02. Agricultural company, ransomware, no backup.** No electronic backup, no
encryption at rest. Logs show no exfiltration, but the logs could have been edited
(para. 28). Restored from paper in 5 working days; minor delivery delays. Outcome:
SA yes, people no. Reason: a risk but not a high one; whether delays make it high
is arguable (paras 26 to 35, 33, 34, 35).

**03. Hospital, ransomware, backup, no exfiltration.** Thousands of patients;
2 working days without system; operations postponed. Outcome: SA yes, people yes.
Reason: health data and an effect on care (paras 36 to 40, 40). Patients treated
years ago may be reached by public communication under Art. 34(3)(c) (para. 39).

**04. Public transport firm, ransomware with exfiltration, backup also encrypted.**
ID card numbers and credit card details; several thousand people. Outcome: SA yes,
people yes. Reason: data left, no usable backup, financial data (paras 41 to 47, 47).
Website notice for people without contact data (para. 47).

### Exfiltration (05 to 07)

**05. Employment agency, malware on a website.** 213 application forms, no special
categories, the toolkit could erase traces, found after a month. Outcome: SA yes,
people yes. Reason: high risk (paras 50 to 55, 55).

**06. Cooking website, SQL injection, hashed passwords.** 1,200 pseudonymous
users, strong hash, salt not compromised; controller informed users voluntarily.
Outcome: document only. Reason: no risk (paras 56 to 62); informing users is good
practice (paras 59, 62).

**07. Bank, credential stuffing.** About 100,000 people's data leaked, about 2,000
accounts logged into, no transactions, detected by the security centre. Outcome: SA
yes, people yes. Reason: notify all 100,000, not only the 2,000 (paras 63 to 68, 68).

### Insider and human error (08, 09)

**08. Employee copies client contact data in the notice period for own business.**
Outcome: SA yes, people no. Reason: the authority notification "will suffice"; telling
people is not mandated but may be beneficial (paras 71 to 77, 77).

**09. Insurance agent sees about two dozen customers' data by faulty Excel file (e-mail).**
Bound by professional secrecy, reported at once, deleted in writing. Outcome:
document only. Reason: no risk (paras 78 to 82, 82). Compare: a trusted recipient,
section 5 of `legal-points.md`.

### Lost or stolen devices and paper (10 to 12)

**10. Day-care centre, break-in, two encrypted tablets stolen.** Turned off, strong
password, backup exists, remote wipe. Outcome: document only. Reason: unlikely to
result in a risk (paras 88 to 92, 92).

**11. Service provider's laptop stolen, not encrypted, no password.** More than
100,000 customers (names, sex, addresses, birth dates), daily backups. Outcome: SA
yes, people yes (paras 93 to 98, 98).

**12. Paper log book of a drug rehabilitation facility stolen.** Health data, no
backup, no safeguards. Outcome: SA yes, people yes, both mandatory (paras 99 to
103, 103).

### Wrong post or e-mail (13 to 16)

The EDPB says that in these cases the cause is human inattention, little can be done
afterwards, so prevention counts most (para. 106).

**13. Retailer swaps two customers' packing bills.** Two orders of shoes; the packing
bills were mixed up, so each customer got the other's order and bill (name, address,
item, price). The retailer recalled the orders and sent them to the right people.
Outcome: document only; SA no, people no. Reason: low risk: no special categories,
no systemic error, only two people, no negative effect identified (para. 107). The
EDPB still says that contacting the two customers "cannot be avoided", because their
help is needed to mitigate the risk (paras 108, 109): free return, and a request to
delete any copies. Paras 106 to 109.

**14. Public employment office e-mails a document with all jobseekers' data to
more than 60,000 people.** A document with name, e-mail address, postal address and
social security number was attached by mistake to a message about trainings. The
office asked all recipients to delete it. Outcome: SA yes, people yes ("self-evident",
para. 113). Reason: a considerable number of people, and the social security number
on top of basic data: high risk (para. 111); the controller cannot force deletion or
know that the recipients comply, so it cannot contain further spreading (para. 112).
Stricter rules for sending such messages were due (para. 110). Paras 110 to 113.

**15. Course participant list goes to 15 former participants.** A list of a five-day
course (names, e-mail addresses, food preferences; two people stated lactose
intolerance) was sent by mistake to 15 former participants. The controller noticed
immediately after sending and asked them to delete the list. Outcome: document only;
SA no, people no. Reason: low risk: few people, little data, and lactose intolerance,
although health data, was assessed as relatively low in this case because misuse is
not apparent and it cannot normally be linked to beliefs (paras 115, 118). The quick
reaction counts as a mitigating factor (para. 116). The EDPB suggests a follow-up
message in Bcc: apologise, ask for deletion, say that the addresses may not be used
(para. 117). Changes it: the text says health data is usually assumed to carry a high
risk (para. 115); other health details, more people or no quick reaction would need a
new assessment. Paras 114 to 118.

**16. Car insurer's enveloping machine puts two letters in one envelope.** Name,
address, date of birth, unmasked vehicle registration number, insurance rates of two
years and approximate mileage; no health, payment or financial data. One policyholder
opened both letters at home. Outcome: SA yes, people no. Reason: effect medium (data
not public, rates), probability of misuse between low and medium; posting on social
networks or contact cannot be ruled out completely (para. 119). The insurer should
have the letter returned at its own expense and tell the recipient not to misuse it
(para. 120); if the mistake becomes frequent, check the machines for a systemic fault
(para. 121). Paras 119 to 121.

### Social engineering (17, 18)

**17. Telecom contact centre changes a customer's billing e-mail address after a
call.** The caller gave the right fiscal number and postal address (known to him), so
the operator made the change; the procedure sent no notice to the old address. The
real customer noticed a month later; the company reverted the change. Outcome: SA yes,
people yes (para. 125). Reason: billing data show habits and contacts and can lead to
material damage and to account takeover elsewhere, so the authentication must meet a
high bar (para. 124). Static, partly public knowledge-based checks are not recommended;
an out-of-band confirmation, for example to the former contact, would solve it
(paras 126 to 128). Paras 124 to 128.

**18. Hypermarket chain: attacker sets e-mail forwarding rules.** Rules moved mails with
words such as "invoice" or "bank account details" to a folder and forwarded them to an
outside address; found after three months through an alert on the folders; a fake
supplier bank account and fake invoices had followed. The attacker received data of 99
employees (name and wage of 89; more of 10 whose contracts had ended). Only the 10
were told. Outcome: SA yes, people yes, and **all 99** (para. 129). Reason: even if the
attacker did not aim at personal data, material and non-material damage and further
attacks (phishing) are possible: high risk (para. 129). Measures named: forced password
change, blocking the sender, removing the rules, an alert on new rules, possibly no
user-set forwarding rules (para. 130). That the attack stayed unseen so long points to
weak detection (para. 131). Paras 129 to 131.

## 4. How to cite a case in the result file

Write it in section 5 of the result (Assessment / Bewertung, see `result-format.md`): "Looks like EDPB 01/2021 case NN (what matches). Differs in
(what). So the case points towards X as an analogy only." There is no field for it in
the YAML head; name the case in the text. If no case fits, say so; do not stretch one.
