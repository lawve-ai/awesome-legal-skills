"""Consistency rules on the head. Each checks that something is present and agrees
with something else, or that a path has what it needs. None says what the law
requires in the case; the rules only catch a result that contradicts itself.

Findings-based, never raise. Every getter degrades safely: a wrong shape at a field
is SCHEMA-1's finding, these rules just skip what they cannot read.
"""
import datetime as _dt

from ..adequacy import load_adequacy
from ..findings import Finding
from ..iso import EU_EEA
from ..registry import rule

SPEC = "references/result-format.md#the-head"
ERR, WARN = "rejection", "warning"
PROCEED = ("proceed", "proceed_with_conditions")
# how far a recommendation or decision goes ahead; used to see a decision that goes further than the advice
_REACH = {"do_not_transfer": 0, "redesign": 1, "proceed_with_conditions": 2, "proceed": 3}
SCC_ROLES = {1: ("controller", "controller"), 2: ("controller", "processor"),
             3: ("processor", "processor"), 4: ("processor", "controller")}
PATHS_WITH_TOOL = ("adequacy", "art46", "art49")
LIST_STALE_DAYS = 30


def _head(head):
    return head if isinstance(head, dict) else {}


def _text(value) -> str:
    return value.strip() if isinstance(value, str) else ""


def _day(value):
    if not isinstance(value, str):
        return None
    try:
        return _dt.date.fromisoformat(value)
    except ValueError:
        return None


def _assessment(h) -> bool:
    return h.get("mode") == "assessment"


def _points(h):
    points = h.get("open_points")
    return [p for p in points if isinstance(p, dict)] if isinstance(points, list) else []


def _blocking(h):
    return [p for p in _points(h) if p.get("blocking") is True]


def _topic_point(h, blocking=None):
    for p in _points(h):
        if p.get("topic") == "importer_subject_to_gdpr" and (blocking is None or p.get("blocking") is blocking):
            return True
    return False


def _departure_for(h, point) -> bool:
    d = h.get("departure")
    return isinstance(d, dict) and d.get("point") == point


def _f(rule_id, category, message, hint, field=None, severity=ERR):
    return Finding(rule_id=rule_id, category=category, severity=severity,
                   message=message, spec_anchor=SPEC, fix_hint=hint, field=field)


# --------------------------------------------------------------------------- SCOPE-1
@rule(id="SCOPE-1", severity=ERR, category="scope",
      description="Chapter V applies, but the importer's country is in the EU/EEA.", spec_anchor=SPEC)
def chapter_v_but_eu_country(head, ctx):
    h = _head(head)
    if not _assessment(h) or h.get("chapter_v_applies") != "applies":
        return []
    country = h.get("country")
    if isinstance(country, str) and country in EU_EEA:
        return [_f("SCOPE-1", "scope",
                   f"The head says Chapter V applies (chapter_v_applies: applies), but the importer's country "
                   f"({country}) is in the EU/EEA. Chapter V governs transfers to countries outside the EU/EEA.",
                   "Check the country. If the importer really is in the EU/EEA, set chapter_v_applies to "
                   "'does_not_apply' and the path to 'no_transfer'; if the importer is outside, correct the country.",
                   field="country")]
    return []


# --------------------------------------------------------------------------- TRANSFER-1
@rule(id="TRANSFER-1", severity=ERR, category="transfer",
      description="'No transfer', the chapter V answer, the path and the recommendation contradict each other.",
      spec_anchor=SPEC)
def transfer_and_path(head, ctx):
    h = _head(head)
    if not _assessment(h):
        return []
    out = []
    path, rec, ch5 = h.get("path"), h.get("recommendation"), h.get("chapter_v_applies")
    if path == "no_transfer" and rec not in (None, "not_applicable"):
        out.append(_f("TRANSFER-1", "transfer",
                      f"The path is 'no_transfer', but the recommendation is '{rec}'. Where there is no transfer "
                      "there is nothing to proceed with, restructure or stop; the only recommendation is 'not_applicable'.",
                      "Set the recommendation to 'not_applicable', or correct the path if there is a transfer after all.",
                      field="recommendation"))
    if rec == "not_applicable" and path not in (None, "no_transfer"):
        out.append(_f("TRANSFER-1", "transfer",
                      f"The recommendation is 'not_applicable', but the path is '{path}'. 'not_applicable' belongs to "
                      "the path 'no_transfer' only.",
                      "Give a real recommendation for this path, or change the path to 'no_transfer'.",
                      field="recommendation"))
    if path == "no_transfer" and ch5 == "applies":
        out.append(_f("TRANSFER-1", "transfer",
                      "The path is 'no_transfer', but chapter_v_applies says Chapter V applies.",
                      "Make the two agree: no transfer means chapter_v_applies: does_not_apply.", field="chapter_v_applies"))
    if path == "no_transfer" and h.get("decision") not in (None, "not_applicable"):
        out.append(_f("TRANSFER-1", "transfer",
                      f"The path is 'no_transfer', but the exporter's decision is '{h.get('decision')}'. Where there is no "
                      "transfer there is nothing to proceed with; the only decision is 'not_applicable'.",
                      "Set the decision to 'not_applicable', or correct the path if there is a transfer after all.",
                      field="decision"))
    if path in PATHS_WITH_TOOL and ch5 == "does_not_apply":
        out.append(_f("TRANSFER-1", "transfer",
                      f"The path is '{path}' (a transfer tool or derogation), but chapter_v_applies says Chapter V does "
                      "not apply.",
                      "Make the two agree: either it is no transfer (path 'no_transfer') or Chapter V applies.",
                      field="chapter_v_applies"))
    return out


# --------------------------------------------------------------------------- ADEQ-1 .. ADEQ-4
def _entry(h, ctx):
    """(entry, list, error finding list). Only for path adequacy."""
    lst, error = load_adequacy(ctx)
    if lst is None:
        return None, None, [_f("ADEQ-1", "adequacy", f"The adequacy list could not be used: {error}",
                               "Restore references/adequacy.json.", field="adequacy_decision")]
    ident = _text(h.get("adequacy_decision"))
    return lst["entries"].get(ident), lst, []


@rule(id="ADEQ-1", severity=ERR, category="adequacy",
      description="Adequacy path: the decision is not in the list, or belongs to another country.", spec_anchor=SPEC)
def adequacy_decision_matches_country(head, ctx):
    h = _head(head)
    if not _assessment(h) or h.get("path") != "adequacy":
        return []
    entry, lst, errs = _entry(h, ctx)
    if errs:
        return errs
    ident = _text(h.get("adequacy_decision"))
    if not ident:
        return []
    entries = lst["entries"]
    country = h.get("country") if isinstance(h.get("country"), str) else None
    intl = h.get("recipient_kind") == "international_organisation"
    if entry is None:
        return [_f("ADEQ-1", "adequacy",
                   f"The adequacy decision '{ident}' is not in references/adequacy.json. A country that is not on the "
                   "Commission's list has no adequacy decision.",
                   "Use the id of an entry in references/adequacy.json. If the country is not in the list, use "
                   "path 'art46' or 'art49' instead.", field="adequacy_decision")]
    if intl:
        if entry.get("kind") == "international_organisation":
            return []
        return [_f("ADEQ-1", "adequacy",
                   f"The decision '{ident}' is for {entry.get('name', ident)}, not for an international organisation.",
                   "Use the decision of the organisation, or correct recipient_kind.", field="adequacy_decision")]
    if country is None:
        return []
    if entry.get("code") != country:
        owner = next((i for i, e in entries.items() if e.get("code") == country), None)
        if owner:
            return [_f("ADEQ-1", "adequacy",
                       f"The decision '{ident}' ({entry.get('name', ident)}) is the decision of another country than "
                       f"the importer's country ({country}). The list has '{owner}' for {country}.",
                       f"Use adequacy_decision: {owner}, or correct the country.", field="adequacy_decision")]
        return [_f("ADEQ-1", "adequacy",
                   f"The importer's country ({country}) is not in the Commission's list, and the decision '{ident}' "
                   f"({entry.get('name', ident)}) is the decision of another country.",
                   "A country without an adequacy decision needs another path ('art46' or 'art49').",
                   field="adequacy_decision")]
    return []


@rule(id="ADEQ-2", severity=ERR, category="adequacy",
      description="Adequacy path: the decision had expired at the date of the result.", spec_anchor=SPEC)
def adequacy_expired(head, ctx):
    h = _head(head)
    if not _assessment(h) or h.get("path") != "adequacy":
        return []
    entry, lst, errs = _entry(h, ctx)
    if entry is None:
        return []
    expiry, today = _day(entry.get("expiry")), _day(h.get("date"))
    if expiry and today and today >= expiry:
        return [_f("ADEQ-2", "adequacy",
                   f"The adequacy decision '{entry.get('id')}' ({entry.get('name')}) ends on {expiry.isoformat()}, "
                   f"and the result is dated {today.isoformat()}. On that date the decision can no longer be relied on.",
                   "Look at the Commission page for a renewal. If there is none, use path 'art46' or 'art49'.",
                   field="adequacy_decision")]
    return []


@rule(id="ADEQ-3", severity=ERR, category="adequacy",
      description="Adequacy path: the recipient is not in the scope of the decision, or the scope is unknown in a result that is no draft; DPF certification.",
      spec_anchor=SPEC)
def adequacy_scope(head, ctx):
    h = _head(head)
    out = []
    if not _assessment(h):
        return out
    if h.get("dpf_status") is not None and h.get("country") != "US":
        out.append(_f("ADEQ-3", "adequacy",
                      "The head holds dpf_status, but the importer's country is not US. The Data Privacy Framework "
                      "is a US framework.", "Remove dpf_status.", field="dpf_status"))
    if h.get("path") != "adequacy":
        return out
    scope = h.get("recipient_in_scope")
    if scope == "out_of_scope":
        out.append(_f("ADEQ-3", "adequacy",
                      "The head says the recipient is outside the scope of the adequacy decision "
                      "(recipient_in_scope: out_of_scope). The adequacy path then does not carry this transfer.",
                      "Use another path ('art46' or 'art49'), or correct the scope if the recipient is in fact covered.",
                      field="recipient_in_scope"))
    elif scope == "unknown" and h.get("status") != "draft":
        out.append(_f("ADEQ-3", "adequacy",
                      "Whether the recipient is in the scope of the adequacy decision is unknown "
                      "(recipient_in_scope: unknown), but the status is not 'draft'.",
                      "Find out (the decision's text; for the US the Data Privacy Framework List), or keep the status 'draft'.",
                      field="recipient_in_scope"))
    if _text(h.get("adequacy_decision")) == "us" and scope == "in_scope" and h.get("dpf_status") != "certified":
        out.append(_f("ADEQ-3", "adequacy",
                      "The US decision covers only organisations certified under the Data Privacy Framework. The head "
                      f"says the recipient is in scope, but dpf_status is {h.get('dpf_status', 'missing')!r}, not 'certified'.",
                      "Check the Data Privacy Framework List, set dpf_status, and set recipient_in_scope to match.",
                      field="dpf_status"))
    return out


@rule(id="ADEQ-4", severity=WARN, category="adequacy",
      description="The adequacy list was checked more than 30 days before the date of the result.", spec_anchor=SPEC)
def adequacy_list_old(head, ctx):
    h = _head(head)
    if not _assessment(h) or h.get("path") in (None, "no_transfer"):
        return []
    lst, error = load_adequacy(ctx)
    if lst is None:
        return [_f("ADEQ-4", "adequacy", f"The adequacy list could not be used: {error}",
                   "Restore references/adequacy.json.", severity=WARN)]
    checked, today = _day(lst.get("list_checked_on")), _day(h.get("date"))
    if checked is None:
        return [_f("ADEQ-4", "adequacy", "The adequacy list has no readable check date (list_checked_on).",
                   "Look at the Commission page today and record the date in the list.", severity=WARN)]
    if today and (today - checked).days > LIST_STALE_DAYS:
        return [_f("ADEQ-4", "adequacy",
                   f"The adequacy list was last checked on {checked.isoformat()}, more than {LIST_STALE_DAYS} days "
                   f"before the date of this result ({today.isoformat()}).",
                   "Look at the Commission's adequacy page today and update references/adequacy.json before you rely on it.",
                   severity=WARN)]
    return []


# --------------------------------------------------------------------------- GDPR-1
@rule(id="GDPR-1", severity=ERR, category="importer",
      description="Art. 46 path: whether the importer is itself subject to the GDPR is unknown without a blocking open point.",
      spec_anchor=SPEC)
def importer_gdpr_unknown(head, ctx):
    h = _head(head)
    if not _assessment(h) or h.get("path") != "art46" or h.get("importer_subject_to_gdpr") != "unknown":
        return []
    if _topic_point(h, blocking=True):
        return []
    return [_f("GDPR-1", "importer",
               "It is not known whether the importer is itself subject to the GDPR (Art. 3(2)), and there is no "
               "blocking open point with topic 'importer_subject_to_gdpr'. Always ask this on the Art. 46 path; the "
               "answer decides whether the standard contractual clauses are made for the case.",
               "Ask the question and fill in the answer, or add a blocking open point with topic "
               "'importer_subject_to_gdpr' and keep the status 'draft'.", field="importer_subject_to_gdpr")]


# --------------------------------------------------------------------------- SCC-1 / SCC-2
@rule(id="SCC-1", severity=ERR, category="sccs",
      description="SCCs for an importer that is itself subject to the GDPR: only as a documented departure, with the open point.",
      spec_anchor=SPEC)
def sccs_with_gdpr_importer(head, ctx):
    h = _head(head)
    if not _assessment(h) or h.get("mechanism") != "sccs" or h.get("importer_subject_to_gdpr") != "subject":
        return []
    if not _departure_for(h, "importer_subject_to_gdpr"):
        going_ahead = ("proceed", "proceed_with_conditions")
        undecided = (h.get("status") == "draft" and h.get("recommendation") not in going_ahead
                     and h.get("decision") not in going_ahead)
        if undecided and _topic_point(h, blocking=True):
            return [_f("SCC-1", "sccs",
                       "The parties want the standard contractual clauses, but the importer is itself subject to the GDPR and "
                       "nobody has decided yet to use them all the same. The draft holds this as a blocking open point.",
                       "Choose another route, or record the 'departure' (name, reason, remaining risk) before anyone "
                       "goes ahead.", field="mechanism", severity=WARN)]
        return [_f("SCC-1", "sccs",
                   "The importer is itself subject to the GDPR, but the mechanism is the standard contractual clauses "
                   "of Decision 2021/914. Those clauses are not made for that case (Art. 1(1), recital 7), and the "
                   "Commission's own clauses for it are not finished. There is no departure recorded.",
                   "Look first at adequacy (US: DPF certification), binding corporate rules or individually authorised "
                   "clauses. If a professional has decided to use the clauses all the same, record a 'departure' with "
                   "point 'importer_subject_to_gdpr', name, reason and remaining risk. If nobody has decided yet: status "
                   "'draft', recommendation 'open' or 'redesign', and a blocking open point with topic "
                   "'importer_subject_to_gdpr'. Never invent a departure.", field="mechanism")]
    out = [_f("SCC-1", "sccs",
              "The standard contractual clauses are used for an importer that is itself subject to the GDPR. This is a "
              "recorded departure (see the departure field); the remaining risk stays with the person named.",
              "Keep the open point until the Commission's clauses for this case exist.", field="departure", severity=WARN)]
    if not _topic_point(h):
        out.append(_f("SCC-1", "sccs",
                      "The departure is recorded, but there is no open point with topic 'importer_subject_to_gdpr'. "
                      "The open point stays until clauses made for this case exist.",
                      "Add a non-blocking open point with topic 'importer_subject_to_gdpr'.", field="open_points"))
    return out


@rule(id="SCC-2", severity=ERR, category="sccs",
      description="The set of standard contractual clauses is not 2021/914.", spec_anchor=SPEC)
def scc_set_vintage(head, ctx):
    h = _head(head)
    if not _assessment(h) or h.get("mechanism") != "sccs" or not isinstance(h.get("scc_set"), str):
        return []
    if h["scc_set"].strip() == "2021/914":
        return []
    return [_f("SCC-2", "sccs",
               f"The set of clauses is '{h['scc_set']}'. Only the clauses of Commission Implementing Decision (EU) "
               "2021/914 can still be used; the earlier sets were repealed and contracts on them ran out on 27 December 2022 "
               "(Art. 4 of the decision).",
               "Use the 2021/914 clauses (write scc_set: 2021/914) or replace the contract.", field="scc_set")]


@rule(id="SCC-3", severity=ERR, category="sccs",
      description="The module does not fit the roles: 1 controller to controller, 2 controller to processor, 3 processor to processor, 4 processor to controller.",
      spec_anchor=SPEC)
def scc_module_vs_roles(head, ctx):
    h = _head(head)
    module = h.get("scc_module")
    if not _assessment(h) or h.get("mechanism") != "sccs" or module not in SCC_ROLES or isinstance(module, bool):
        return []
    exporter, importer = h.get("exporter_role"), h.get("importer_role")
    if exporter not in ("controller", "processor") or importer not in ("controller", "processor"):
        return []
    want = SCC_ROLES[module]
    if (exporter, importer) == want:
        return []
    return [_f("SCC-3", "sccs",
               f"Module {module} of the clauses is for a transfer from a {want[0]} to a {want[1]}, but the head says the "
               f"exporter is a {exporter} and the importer a {importer} (Decision 2021/914, headings of the modules).",
               "Choose the module that fits the roles (1 controller to controller, 2 controller to processor, 3 processor "
               "to processor, 4 processor to controller), or correct the roles.", field="scc_module")]


@rule(id="SCC-4", severity=ERR, category="sccs",
      description="Conclusion 'not_required' (Module 4, pure return, Section III does not apply) with anything but SCCs and Module 4.",
      spec_anchor=SPEC)
def not_required_only_module_4(head, ctx):
    h = _head(head)
    if not _assessment(h) or h.get("law_practice_conclusion") != "not_required":
        return []
    if h.get("mechanism") == "sccs" and h.get("scc_module") == 4:
        return []
    return [_f("SCC-4", "sccs",
               "The conclusion on law and practice is 'not_required'. That value is only for standard contractual clauses "
               "of Module 4, where an EU processor sends back only the data it received from its third-country controller "
               "(Decision 2021/914, recital 16; Section III does not apply).",
               "Use one of the other conclusions, or use mechanism 'sccs' with scc_module 4 if this is really a pure return.",
               field="law_practice_conclusion")]


# --------------------------------------------------------------------------- A49-1 / A49-2
@rule(id="A49-1", severity=ERR, category="art49",
      description="Art. 49: the letter is unknown; (b), (c), (e) for ongoing transfers go ahead only as a documented departure.",
      spec_anchor=SPEC)
def art49_letter_and_frequency(head, ctx):
    h = _head(head)
    if not _assessment(h) or h.get("path") != "art49":
        return []
    out = []
    letter, freq, rec = h.get("art49_letter"), h.get("frequency"), h.get("recommendation")
    dec = h.get("decision")
    if letter == "unknown" and not (h.get("status") == "draft" and _blocking(h)):
        out.append(_f("A49-1", "art49",
                      "The Art. 49 ground is unknown (art49_letter: unknown). A derogation without a named ground "
                      "cannot be assessed.",
                      "Name the ground (a to g, or 'compelling'). Only a draft with a blocking open point may leave it open.",
                      field="art49_letter"))
    going = [what for what, value in (("recommendation", rec), ("decision", dec)) if value in PROCEED]
    if letter in ("b", "c", "e") and freq in ("ongoing", "unknown") and going:
        how = "an ongoing transfer" if freq == "ongoing" else "a transfer of which it is not known how often it happens (treated as ongoing)"
        what = " and the ".join(going) + (" goes" if len(going) == 1 else " go") + " ahead"
        if _departure_for(h, "art49_ongoing"):
            out.append(_f("A49-1", "art49",
                          f"Art. 49(1)({letter}) is relied on for {how} and the {what}. "
                          "Recital 111 limits these grounds to occasional transfers (EDPB Guidelines 2/2018). This is a recorded departure.",
                          "Keep the departure's reason and remaining risk visible to the decider.", field="departure",
                          severity=WARN))
        else:
            out.append(_f("A49-1", "art49",
                          f"Art. 49(1)({letter}) is relied on for {how} and the {what}. "
                          "Recital 111 limits these grounds to occasional transfers (EDPB Guidelines 2/2018); the skill "
                          "advises against resting ongoing transfers on them alone. There is no departure recorded.",
                          "Use a transfer tool under Art. 46 for the ongoing transfer, or record a 'departure' with point "
                          "'art49_ongoing', name, reason and remaining risk. If it is not known how often the transfer happens, "
                          "find out.", field="decision" if "decision" in going else "recommendation"))
    return out


@rule(id="A49-2", severity=ERR, category="art49",
      description="Art. 49 'compelling legitimate interests' for an ongoing transfer.", spec_anchor=SPEC)
def art49_compelling_ongoing(head, ctx):
    h = _head(head)
    if _assessment(h) and h.get("path") == "art49" and h.get("art49_letter") == "compelling" \
            and h.get("frequency") == "ongoing":
        return [_f("A49-2", "art49",
                   "The ground is 'compelling legitimate interests' (Art. 49(1) second subparagraph), but the transfer is "
                   "ongoing. That ground requires a transfer that is not repetitive and concerns a limited number of data subjects.",
                   "Use a transfer tool under Art. 46 for an ongoing transfer.", field="frequency")]
    return []


# --------------------------------------------------------------------------- OPEN-1
_OPEN_VALUES = (("chapter_v_applies", "open"), ("importer_subject_to_gdpr", "unknown"),
                ("recipient_in_scope", "unknown"), ("dpf_status", "unknown"), ("art49_letter", "unknown"),
                ("frequency", "unknown"), ("access_in_clear", "unknown"), ("onward_transfers", "unknown"),
                ("law_practice_conclusion", "open"), ("path", "open"), ("recommendation", "open"),
                ("mechanism", "unknown"), ("exporter_role", "unknown"), ("importer_role", "unknown"),
                ("scc_module", "unknown"))


@rule(id="OPEN-1", severity=ERR, category="open",
      description="A field says 'unknown' or 'open', but the head lists no open point.", spec_anchor=SPEC)
def open_value_needs_open_point(head, ctx):
    h = _head(head)
    if not _assessment(h) or _points(h):
        return []
    found = [f"{k}: {v}" for k, v in _OPEN_VALUES if h.get(k) == v]
    if not found:
        return []
    return [_f("OPEN-1", "open",
               "The head leaves something unknown or open (" + "; ".join(found) + "), but lists no open point. "
               "Unknown facts are never assumed; they become open points.",
               "Add an open point for each (text and blocking true or false), or fill in the answer.", field="open_points")]


# --------------------------------------------------------------------------- REC-1
_NEEDED_FOR_PROCEED = (("path", "open"), ("chapter_v_applies", "open"), ("law_practice_conclusion", "open"),
                       ("recipient_in_scope", "unknown"), ("art49_letter", "unknown"), ("mechanism", "unknown"))


@rule(id="REC-1", severity=ERR, category="open",
      description="A recommendation to proceed while the path, Chapter V, the conclusion, the scope, the letter or the tool is open; a plain proceed with a blocking open point.",
      spec_anchor=SPEC)
def proceed_needs_answers(head, ctx):
    h = _head(head)
    rec = h.get("recommendation")
    if not _assessment(h) or rec not in PROCEED:
        return []
    out = []
    open_now = [f"{k}: {v}" for k, v in _NEEDED_FOR_PROCEED if h.get(k) == v]
    if open_now:
        out.append(_f("REC-1", "open",
                      f"The recommendation is '{rec}', but the head leaves the basis open ({'; '.join(open_now)}). "
                      "A transfer cannot be recommended while the path, the tool or the assessment is still open.",
                      "Settle it, or use the recommendation 'open' (or 'redesign') and keep the status 'draft'.",
                      field="recommendation"))
    if rec == "proceed" and _blocking(h):
        out.append(_f("REC-1", "open",
                      f"The recommendation is a plain 'proceed', but {len(_blocking(h))} blocking open point(s) remain.",
                      "Settle the blocking points, or use 'proceed_with_conditions' with the stops, or the recommendation 'open'.",
                      field="recommendation"))
    return out


# --------------------------------------------------------------------------- CONCL-1 / MEAS-1
@rule(id="CONCL-1", severity=ERR, category="conclusion",
      description="Conclusion 'measures needed' without a measure (error); 'no reason to believe' with measures named (warning: does the transfer rely on them?); conclusion open in a result that is no draft (error).",
      spec_anchor=SPEC)
def conclusion_consistency(head, ctx):
    h = _head(head)
    if not _assessment(h):
        return []
    out = []
    concl = h.get("law_practice_conclusion")
    measures = h.get("measures") if isinstance(h.get("measures"), list) else []
    if concl == "measures_needed" and not measures:
        out.append(_f("CONCL-1", "conclusion",
                      "The conclusion on law and practice is 'measures_needed', but no measure is named.",
                      "Name the measures relied on (measures: name and in_place), or change the conclusion.",
                      field="measures"))
    if concl in ("no_reason_to_believe", "no_problem_found") and measures:
        out.append(_f("CONCL-1", "conclusion",
                      f"The conclusion on law and practice is '{concl}', and measures are named. Measures taken "
                      "voluntarily are lawful, but then the transfer does not rely on them. Does it?",
                      "If the transfer relies on the measures, change the conclusion to 'measures_needed'. If they are "
                      "voluntary, say so in section 7 and keep the conclusion.", field="measures", severity=WARN))
    if concl == "open" and h.get("status") != "draft":
        out.append(_f("CONCL-1", "conclusion",
                      "The conclusion on law and practice is still open, but the status is not 'draft'.",
                      "Finish the assessment of law and practice, or set the status back to 'draft'.",
                      field="law_practice_conclusion"))
    return out


@rule(id="MEAS-1", severity=ERR, category="conclusion",
      description="Recommendation goes ahead although no measure works, measures are not in place or stops remain; 'proceed_with_conditions' with no stop.",
      spec_anchor=SPEC)
def recommendation_vs_measures(head, ctx):
    h = _head(head)
    if not _assessment(h):
        return []
    out = []
    rec = h.get("recommendation")
    if h.get("law_practice_conclusion") == "no_measure_works" and rec in PROCEED:
        out.append(_f("MEAS-1", "conclusion",
                      f"The conclusion says no measure works (no_measure_works), but the recommendation is '{rec}'. "
                      "Where no measure works, the transfer is not started or is suspended (EDPB Recommendations 01/2020, para. 57).",
                      "Recommend 'redesign' or 'do_not_transfer', or correct the conclusion.", field="recommendation"))
    measures = [m for m in (h.get("measures") or []) if isinstance(m, dict)] if isinstance(h.get("measures"), list) else []
    missing = [m.get("name", "?") for m in measures if m.get("in_place") is False]
    if rec == "proceed" and missing:
        out.append(_f("MEAS-1", "conclusion",
                      f"The recommendation is a plain 'proceed', but {len(missing)} measure(s) relied on are not in place "
                      f"({', '.join(str(x) for x in missing[:3])}).",
                      "Use 'proceed_with_conditions' and list them as stops, or put the measures in place first.",
                      field="recommendation"))
    stops = h.get("stops") if isinstance(h.get("stops"), list) else []
    if rec == "proceed" and stops:
        out.append(_f("MEAS-1", "conclusion",
                      "The recommendation is a plain 'proceed', but the result lists stops (things to do before the "
                      "transfer starts).",
                      "Use 'proceed_with_conditions', or remove the stops if there are none.", field="stops"))
    if rec == "proceed_with_conditions" and not [s for s in stops if isinstance(s, str) and s.strip()]:
        out.append(_f("MEAS-1", "conclusion",
                      "The recommendation is 'proceed_with_conditions', but the result lists no stop. Conditions are "
                      "things to do before the transfer starts, so at least one stop must name them.",
                      "List each condition as a stop, or use a plain 'proceed' if there is none.",
                      field="stops"))
    return out


# --------------------------------------------------------------------------- STATE-1 / DECIDE-1 / DECIDE-2
@rule(id="STATE-1", severity=ERR, category="state",
      description="A blocking open point, or any unknown or open value (tool, roles, module, path, Chapter V, recommendation, conclusion ...), but the status is not 'draft'.",
      spec_anchor=SPEC)
def status_vs_open(head, ctx):
    h = _head(head)
    if not _assessment(h) or h.get("status") in (None, "draft"):
        return []
    why = []
    if _blocking(h):
        why.append(f"{len(_blocking(h))} blocking open point(s)")
    why += [f"{k} is {v}" for k, v in _OPEN_VALUES if h.get(k) == v]
    if not why:
        return []
    return [_f("STATE-1", "state",
               f"The status is '{h.get('status')}', but the head still holds: {'; '.join(why)}. A result with these "
               "cannot be ready for a decision.",
               "Settle them, or set the status back to 'draft'.", field="status")]


@rule(id="DECIDE-1", severity=ERR, category="decision",
      description="Status 'decided' without the decision, who decided and when; or a decision with a status other than 'decided'.",
      spec_anchor=SPEC)
def decided_needs_decision(head, ctx):
    h = _head(head)
    if not _assessment(h):
        return []
    if h.get("status") != "decided":
        if h.get("decision"):
            return [_f("DECIDE-1", "decision",
                       f"The head holds a decision ('{h.get('decision')}'), but the status is '{h.get('status')}', not 'decided'.",
                       "Set the status to 'decided' if the exporter has decided, or remove the decision.", field="status")]
        return []
    missing = [k for k in ("decision", "decided_by", "decided_on") if not h.get(k)]
    if not missing:
        return []
    return [_f("DECIDE-1", "decision",
               f"The status is 'decided', but the head lacks: {', '.join(missing)}.",
               "Fill in what the exporter decided, who decided and on which date, or set the status back.",
               field=missing[0])]


@rule(id="DECIDE-3", severity=ERR, category="decision",
      description="The decision is dated later than the result.", spec_anchor=SPEC)
def decided_on_after_date(head, ctx):
    h = _head(head)
    decided, today = _day(h.get("decided_on")), _day(h.get("date"))
    if not _assessment(h) or not decided or not today or decided <= today:
        return []
    return [_f("DECIDE-3", "decision",
               f"The decision is dated {decided.isoformat()}, later than the date of the result ({today.isoformat()}). "
               "A result cannot record a decision that has not yet been taken.",
               "Correct decided_on, or write a new version of the result with its own date once the exporter has decided.",
               field="decided_on")]


@rule(id="DECIDE-4", severity=WARN, category="decision",
      description="The decision goes further than the recommendation, or goes ahead although no measure works or a measure is not in place.",
      spec_anchor=SPEC)
def decision_goes_further(head, ctx):
    h = _head(head)
    dec, rec = h.get("decision"), h.get("recommendation")
    if not _assessment(h) or not isinstance(dec, str):
        return []
    out = []
    if dec in _REACH and rec in _REACH and _REACH[dec] > _REACH[rec]:
        out.append(_f("DECIDE-4", "decision",
                      f"The exporter's decision ('{dec}') goes further than the recommendation ('{rec}').",
                      "Make sure the reason (deviation_reason) names what changed, and that the decider has seen the open risk.",
                      field="decision", severity=WARN))
    if dec in PROCEED and h.get("law_practice_conclusion") == "no_measure_works":
        out.append(_f("DECIDE-4", "decision",
                      f"The decision is '{dec}', although the conclusion says no measure works (no_measure_works). "
                      "Where no measure works, the transfer is not started or is suspended (EDPB Recommendations 01/2020, para. 57).",
                      "Check the decision with the person who took it; record the reason.", field="decision", severity=WARN))
    measures = h.get("measures") if isinstance(h.get("measures"), list) else []
    missing = [m.get("name", "?") for m in measures if isinstance(m, dict) and m.get("in_place") is False]
    if dec == "proceed" and missing:
        out.append(_f("DECIDE-4", "decision",
                      f"The decision is a plain 'proceed', although {len(missing)} measure(s) relied on are not in place "
                      f"({', '.join(str(x) for x in missing[:3])}).",
                      "Put the measures in place first, or decide 'proceed_with_conditions' with the stops.",
                      field="decision", severity=WARN))
    return out


@rule(id="DECIDE-2", severity=ERR, category="decision",
      description="The decision differs from the recommendation without a reason.", spec_anchor=SPEC)
def decision_vs_recommendation(head, ctx):
    h = _head(head)
    if not _assessment(h):
        return []
    dec, rec = h.get("decision"), h.get("recommendation")
    if dec and rec and dec != rec and not _text(h.get("deviation_reason")):
        return [_f("DECIDE-2", "decision",
                   f"The exporter's decision ('{dec}') differs from the recommendation ('{rec}'), and no reason is given.",
                   "Add deviation_reason: why the exporter decided differently.", field="deviation_reason")]
    return []


# --------------------------------------------------------------------------- REVIEW-1
@rule(id="REVIEW-1", severity=WARN, category="review",
      description="No review date (every path except 'no_transfer').", spec_anchor=SPEC)
def review_date_missing(head, ctx):
    h = _head(head)
    if not _assessment(h) or h.get("path") in (None, "no_transfer") or h.get("review_date"):
        return []
    return [_f("REVIEW-1", "review",
               "The result has no review date (review_date). Adequacy decisions, the law of the country and the "
               "measures change; a transfer assessment is looked at again.",
               "Add review_date: the date on which the result is to be looked at again.", field="review_date",
               severity=WARN)]


@rule(id="REVIEW-2", severity=ERR, category="review",
      description="The review date is not after the date of the result.", spec_anchor=SPEC)
def review_date_not_after_date(head, ctx):
    h = _head(head)
    review, today = _day(h.get("review_date")), _day(h.get("date"))
    if not _assessment(h) or not review or not today or review > today:
        return []
    return [_f("REVIEW-2", "review",
               f"The review date ({review.isoformat()}) is not after the date of the result ({today.isoformat()}). "
               "A review lies in the future.",
               "Set review_date to the day on which the result is to be looked at again.", field="review_date")]


@rule(id="REVIEW-3", severity=WARN, category="review",
      description="The review date is after the expiry of the adequacy decision.", spec_anchor=SPEC)
def review_after_adequacy_expiry(head, ctx):
    h = _head(head)
    if not _assessment(h) or h.get("path") != "adequacy":
        return []
    entry, _lst, errs = _entry(h, ctx)
    if errs or entry is None:
        return []
    expiry, review = _day(entry.get("expiry")), _day(h.get("review_date"))
    if not expiry or not review or review <= expiry:
        return []
    return [_f("REVIEW-3", "review",
               f"The review date ({review.isoformat()}) is after the end of the adequacy decision '{entry.get('id')}' "
               f"({expiry.isoformat()}).",
               "Set the review before the decision ends, so that the exporter knows in time whether it is renewed.",
               field="review_date", severity=WARN)]
