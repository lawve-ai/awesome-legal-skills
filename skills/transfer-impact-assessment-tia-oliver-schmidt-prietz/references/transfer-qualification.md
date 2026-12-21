# Is it a transfer? (gate 1)

Source: EDPB Guidelines 05/2021 v2.0 (adopted 14 February 2023), sections 2 to 4 and Examples 1 to 12, read on
21 December 2026. Link: https://www.edpb.europa.eu/system/files/documents/2023-02/edpb_guidelines_05-2021_interplay_between_the_application_of_art3-chapter_v_of_the_gdpr_v2_en_0.pdf
Check again if older than six months (after 21 June 2027).

## Contents
1. The three criteria
2. How to ask
3. The useful examples (numbers as in the Guidelines)
4. Not a transfer, but still a risk (section 4)
5. What to write

## 1. The three criteria

All three must be met, for this processing (not for the company in general):

1. **The exporter is subject to the GDPR** for the processing (Art. 3). A controller outside the EU can be an
   exporter if Art. 3(2) applies to the processing (section 2.1).
2. **The exporter discloses the data or makes it available** to another controller, joint controller or
   processor (section 2.2). Making available includes creating an account, granting access, accepting a remote
   access request, or handing over a password. **Remote access from a third country, even only by display on a
   screen in support, and cloud storage outside the EEA, count** if the three criteria are met. Companies of one
   group may be separate controllers or processors; disclosure between them can be a transfer.
3. **The importer is in a third country**, whether or not the importer is itself subject to the GDPR for this
   processing, or is an international organisation (section 2.3).

If one is missing: no transfer, Chapter V does not apply. Then go to section 4 below.

## 2. How to ask

Ask for facts, never assume: who sends, who receives, in which country, in what role; is the receiver a separate
legal entity (same group is not the same entity); does the receiver get the data or only access; does the data
subject give the data directly to the receiver; is any processor or sub-processor outside the EEA.

## 3. The useful examples

| No. | Case | Result |
|---|---|---|
| 1 | Third-country controller (Art. 3(2)) collects directly from a person in the EU | no transfer (no exporter); the controller must still apply the GDPR |
| 3 | Person in the EU books a hotel in New York by its own site; the hotel does not target the EU | no transfer; the GDPR does not apply |
| 4 | EEA online travel agency collects the booking and sends it to the New York hotel | transfer |
| 5 | EU controller sends data to a processor in a third country | transfer; the controller is also responsible under Chapter V |
| 6 | EU processor sends data back to its controller in a third country | transfer |
| 7 | EU processor sends data to a sub-processor in a third country | transfer |
| 8 | Employee of an EU controller on a business trip uses his laptop abroad | no transfer: the employee is part of the controller |
| 9 | EU subsidiary (controller) shares employee data with its third-country parent (processor) | transfer |
| 10 | EU processor returns data to a controller without EU establishment under Art. 3(2) | transfer |
| 11 | Third-country processor accesses data stored in the EU remotely (support) | transfer |
| 12 | EU processor owned by a third-country parent, subject to its law | no transfer at engagement; a disclosure to a third-country authority on request would be one; the controller checks the processor's guarantees (Art. 28(1), recital 81) |

Example 2 (third-country controller uses a processor outside the EU): the disclosure from the data subject is no
transfer; the controller's own disclosure to its processor is the controller's matter. The text read was cut at
that point: read Example 2 in the Guidelines before relying on it.

## 4. Not a transfer, but still a risk

Section 4 of the Guidelines: the controller "remains accountable for its processing activities, regardless of
where they take place". Risks from "conflicting national laws or disproportionate government access in a third
country ... must be considered" for Art. 5, 24, 32 and further articles. "A controller may very well conclude
that extensive security measures are needed, or even that it would not be lawful" to proceed. An example is
that employees may not be allowed to bring laptops to certain countries. Individuals should as a rule be told
that data are processed outside the EU. The list of articles in the text read was cut after Art. 33: do not
quote the end of the list. If the exporter is not subject to the GDPR for this processing (criterion 1), the
Guidelines do not say what applies; write only that Chapter V does not apply.

## 5. What to write

Path `no_transfer`, recommendation `not_applicable`, no tool, no `country` needed beyond the importer's. Say which
criterion is missing and why. Where the exporter is subject to the GDPR for the processing, name the duties that stay (Art. 5, 24, 32 and the risk
in section 4; Art. 28 for a processor under third-country law) and offer `toms-art32` for the security side. No review date is needed.
