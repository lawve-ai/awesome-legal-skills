"""Consistency rules on the head. Each checks that something is present and
agrees with something else. None says what the law requires in the case.

Findings-based, never raise. Every getter degrades safely: a wrong shape at a
field is SCHEMA-1's finding, these rules just skip what they cannot read.
The ENISA number is read by ENISA-1 and ENISA-2 only; no other rule uses it.
"""
import re
from datetime import timedelta, timezone

from ..findings import Finding
from ..registry import rule
from ..timeutil import is_impossible_day, parse_aware, parse_day, parse_time

SPEC = "references/result-format.md#the-head"
ERR, WARN = "rejection", "warning"
_TIME_LOOKS_LIKE = re.compile(r"^\d{4}-\d{2}-\d{2}T")
_RISKY = ("risk", "high_risk")
_TELL = ("inform", "public_communication")
_TIME_FIELDS = ("aware_at", "notification_due", "notified_at", "people_informed_at",
                "controller_informed_at", "contract_deadline", "decided_on")
_EPS = 1e-9
_EI_SCALE = (0.25, 0.5, 0.75, 1.0)
_DPC_SCALE = (1, 2, 3, 4)


def _head(head):
    return head if isinstance(head, dict) else {}


def _text(value) -> str:
    return value.strip() if isinstance(value, str) else ""


def _num(value):
    """A number from the head; a bool is never a number."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    return float(value)


def _blocking_points(h):
    points = h.get("open_points")
    return [p for p in points if isinstance(p, dict) and p.get("blocking") is True] \
        if isinstance(points, list) else []


def _finding(rule_id, category, message, hint, field=None, severity=ERR):
    return Finding(rule_id=rule_id, category=category, severity=severity,
                   message=message, spec_anchor=SPEC, fix_hint=hint, field=field)


# --------------------------------------------------------------------------- BREACH-1
@rule(id="BREACH-1", severity=ERR, category="breach",
      description="'personal_data_breach: not_a_breach' next to a risk, a recommendation to notify or a decision to notify.",
      spec_anchor=SPEC)
def no_breach_but_notification(head, ctx):
    h = _head(head)
    if h.get("personal_data_breach") != "not_a_breach":
        return []
    clash = []
    if h.get("risk") in _RISKY:
        clash.append(f"risk: {h['risk']}")
    if h.get("authority") == "notify":
        clash.append("authority: notify")
    if h.get("people") in _TELL:
        clash.append(f"people: {h['people']}")
    if h.get("decision_authority") == "notify":
        clash.append("decision_authority: notify")
    if h.get("decision_people") in _TELL:
        clash.append(f"decision_people: {h['decision_people']}")
    if not clash:
        return []
    return [_finding(
        "BREACH-1", "breach",
        "The head says there is no personal data breach (personal_data_breach: not_a_breach), but also holds "
        + "; ".join(clash) + ". These statements contradict each other.",
        "Either it is a breach (set personal_data_breach to 'confirmed' or 'open') or the risk, recommendation "
        "and decision fields must not point to a notification.", field="personal_data_breach")]


# --------------------------------------------------------------------------- RISK-1
@rule(id="RISK-1", severity=ERR, category="risk",
      description="Risk and recommendation contradict each other (authority, people).",
      spec_anchor=SPEC)
def risk_and_recommendation(head, ctx):
    h = _head(head)
    out = []
    risk, authority, people = h.get("risk"), h.get("authority"), h.get("people")
    if risk in _RISKY and authority == "not_required":
        out.append(_finding(
            "RISK-1", "risk",
            f"The head gives a risk to the people (risk: {risk}), but the recommendation is that the "
            "authority need not be notified (authority: not_required). Art. 33(1) asks for notification "
            "unless the breach is unlikely to result in a risk.",
            "Change the recommendation to 'notify', or change the risk to 'unlikely' with the reason.",
            field="authority"))
    if people in _TELL and authority == "not_required":
        out.append(_finding(
            "RISK-1", "risk",
            f"The head recommends telling the people (people: {people}) but not notifying the authority "
            "(authority: not_required). Art. 34 presupposes a high risk, which Art. 33 covers too.",
            "Correct whichever statement is wrong.", field="people"))
    if risk == "high_risk" and people == "not_required":
        if h.get("art34_3_exception") not in ("a", "b") or not _text(h.get("art34_3_reason")):
            out.append(_finding(
                "RISK-1", "risk",
                "The head gives a high risk (risk: high_risk) and says the people need not be told "
                "(people: not_required), without an exception under Art. 34(3)(a) or (b) and its reason.",
                "Tell the people ('inform'), or record exception 'a' or 'b' in art34_3_exception with "
                "art34_3_reason.", field="people"))
    if risk == "unlikely" and people in _TELL:
        out.append(_finding(
            "RISK-1", "risk",
            f"The risk is 'unlikely' but the recommendation is to tell the people ({people}). Art. 34 "
            "requires a high risk; telling them anyway is voluntary.",
            "If it is voluntary, say so in the text; otherwise correct the risk or the recommendation.",
            field="people", severity=WARN))
    return out


# --------------------------------------------------------------------------- RISK-2
@rule(id="RISK-2", severity=ERR, category="risk",
      description="'authority: not_required' or 'people: not_required' (or not_inform) while the risk or the breach question is open, or a blocking open point stands; no reason given.",
      spec_anchor=SPEC)
def not_required_needs_closed_question_and_reason(head, ctx):
    h = _head(head)
    out = []
    open_what = [n for n in ("risk", "personal_data_breach") if h.get(n) == "open"]
    blocking = _blocking_points(h)
    if h.get("authority") == "not_required":
        if open_what:
            out.append(_finding(
                "RISK-2", "risk",
                f"The head says the authority need not be notified, but {' and '.join(open_what)} is still "
                "open. While the question is open the recommendation cannot be 'not_required' "
                "(EDPB 9/2022, para. 119: in doubt, notify).",
                "Settle the open question, or set authority to 'notify' or 'open'.", field="authority"))
        if blocking:
            out.append(_finding(
                "RISK-2", "risk",
                "The head says the authority need not be notified (authority: not_required), but a blocking "
                "open point still stands. A missing fact that could change the answer is not a reason to "
                "stay silent (EDPB 9/2022, para. 119: in doubt, notify).",
                "Settle the blocking open point first, or set authority to 'open' (or 'notify' in doubt), "
                "and write what would settle it.", field="authority"))
        if not _text(h.get("no_notification_reason")):
            out.append(_finding(
                "RISK-2", "risk",
                "The authority is not to be notified (authority: not_required), but no reason is written "
                "(no_notification_reason). The reason belongs in the record (Art. 33(5)).",
                "Write the reason in no_notification_reason.", field="no_notification_reason"))
    if open_what:
        for name, bad in (("people", "not_required"), ("decision_people", "not_inform")):
            if h.get(name) == bad:
                out.append(_finding(
                    "RISK-2", "risk",
                    f"The head says the people need not be told ({name}: {bad}), but "
                    f"{' and '.join(open_what)} is still open. Settle the question first.",
                    f"Settle the open question, or set {name} to 'open'.", field=name))
    return out


# --------------------------------------------------------------------------- EXC-1
@rule(id="EXC-1", severity=ERR, category="exception",
      description="An Art. 34(3) exception without reason; 'public_communication' without exception c; exception a or b next to telling the people; exception c next to 'not_required'; an exception when the risk is not high (warning).",
      spec_anchor=SPEC)
def exception_rules(head, ctx):
    h = _head(head)
    exc = h.get("art34_3_exception")
    out = []
    shown = [(n, h.get(n)) for n in ("people", "decision_people") if h.get(n) == "public_communication"]
    if shown and exc != "c":
        name = shown[0][0]
        out.append(_finding(
            "EXC-1", "exception",
            f"The head has {name}: public_communication, but exception c of Art. 34(3) is not recorded "
            "(art34_3_exception). A public communication takes the place of telling the people one by one "
            "only when that would take disproportionate effort.",
            "Record exception 'c' with its reason, or tell the people directly (inform).", field=name))
    if exc not in ("a", "b", "c"):
        return out
    if not _text(h.get("art34_3_reason")):
        out.append(_finding(
            "EXC-1", "exception",
            f"An exception under Art. 34(3)({exc}) is recorded, but no reason is written (art34_3_reason).",
            "Write why the exception applies.", field="art34_3_reason"))
    if exc in ("a", "b"):
        for name in ("people", "decision_people"):
            if h.get(name) in _TELL:
                out.append(_finding(
                    "EXC-1", "exception",
                    f"Exception ({exc}) of Art. 34(3) says the people need not be told, but the head has "
                    f"{name}: {h[name]}. The two contradict each other.",
                    "Remove the exception, or set the recommendation to 'not_required'.", field=name))
    if exc == "c" and h.get("people") == "not_required":
        out.append(_finding(
            "EXC-1", "exception",
            "Exception (c) of Art. 34(3) means a public communication (or telling the people who can "
            "be reached directly, and the rest by public communication), but 'people' is 'not_required'.",
            "Set people to 'public_communication' (or 'inform' when some people are reached directly), "
            "or record the right exception.", field="people"))
    if h.get("risk") != "high_risk":
        out.append(_finding(
            "EXC-1", "exception",
            "An Art. 34(3) exception is recorded, but the risk is not 'high_risk'. The exceptions only "
            "matter at a high risk.",
            "Remove the exception, or correct the risk.", field="art34_3_exception", severity=WARN))
    return out


# --------------------------------------------------------------------------- TIME-1
@rule(id="TIME-1", severity=ERR, category="time",
      description="A time without offset; notification_due later than aware_at + 72 hours; an unknown awareness time handled wrongly.",
      spec_anchor=SPEC)
def time_rules(head, ctx):
    h = _head(head)
    out = []
    for name in _TIME_FIELDS:
        value = h.get(name)
        if not isinstance(value, str) or not _TIME_LOOKS_LIKE.match(value.strip()):
            continue
        parsed, has_offset = parse_time(value)
        if parsed is None:
            out.append(_finding(
                "TIME-1", "time", f"Field '{name}' is not a real time ({value!r}).",
                "Write an ISO time with offset, for example \"2026-12-18T17:40+01:00\".", field=name))
        elif not has_offset:
            out.append(_finding(
                "TIME-1", "time",
                f"Field '{name}' has no offset from UTC ({value!r}). Without an offset the 72 hours "
                "cannot be counted safely, least of all across a clock change.",
                "Add the offset, for example +01:00 in winter or +02:00 in summer in Germany.", field=name))
    for name in ("date", "decided_on"):
        if is_impossible_day(h.get(name)):
            out.append(_finding(
                "TIME-1", "time", f"Field '{name}' is not a real date ({h.get(name)!r}).",
                "Write a real date as YYYY-MM-DD.", field=name))
    aware_raw = h.get("aware_at")
    aware, due = parse_aware(aware_raw), parse_aware(h.get("notification_due"))
    if aware is not None and due is not None and due.astimezone(timezone.utc) < aware.astimezone(timezone.utc):
        out.append(_finding(
            "TIME-1", "time",
            "notification_due lies before aware_at. A due time cannot be earlier than the moment "
            "the organisation became aware.",
            "Correct notification_due, or aware_at. scripts/deadline.py computes the latest time.",
            field="notification_due"))
    if aware is not None and due is not None and due.astimezone(timezone.utc) > aware.astimezone(timezone.utc) + timedelta(hours=72):
        out.append(_finding(
            "TIME-1", "time",
            "notification_due is later than 72 hours after aware_at (counted in absolute hours). "
            "Art. 33(1) allows 72 hours at most, and later only with reasons for the delay.",
            "Set notification_due to aware_at plus 72 hours at the latest; an earlier time is fine. "
            "scripts/deadline.py computes it.", field="notification_due"))
    if aware_raw == "unknown":
        if h.get("notification_due") is not None:
            out.append(_finding(
                "TIME-1", "time",
                "aware_at is 'unknown', yet a due time is given. Without an awareness time there is "
                "no safe due time.",
                "Remove notification_due until aware_at is known.", field="notification_due"))
        if not _blocking_points(h) and h.get("personal_data_breach") != "not_a_breach":
            out.append(_finding(
                "TIME-1", "time",
                "aware_at is 'unknown', but no blocking open point says what is missing.",
                "Add a blocking open point: who needs to establish when the organisation became aware.",
                field="open_points"))
    return out


# --------------------------------------------------------------------------- TIME-2
def _before_aware(value, aware):
    """True if `value` (a time with offset, or a plain date) lies before the awareness time.
    A plain date gets one day of tolerance: it carries no time zone."""
    moment = parse_aware(value)
    if moment is not None:
        return moment < aware
    day = parse_day(value)
    return day is not None and day < aware.date() - timedelta(days=1)


@rule(id="TIME-2", severity=ERR, category="time",
      description="Notified later than aware_at + 72 hours without a reason; an action or the result dated before awareness; the 72 hours are over and nothing was notified.",
      spec_anchor=SPEC)
def sequence_rules(head, ctx):
    h = _head(head)
    out = []
    aware = parse_aware(h.get("aware_at"))
    limit = aware + timedelta(hours=72) if aware is not None else None
    notified = parse_aware(h.get("notified_at"))
    # Lateness is measured against awareness + 72 hours, not against notification_due:
    # an earlier own target that was missed is not a late notification.
    if (notified is not None and limit is not None and notified.astimezone(timezone.utc) > limit.astimezone(timezone.utc)
            and not _text(h.get("delay_reason"))):
        out.append(_finding(
            "TIME-2", "time",
            "The authority was notified more than 72 hours after aware_at, and no reason for the delay is "
            "written (delay_reason). Art. 33(1) requires the reasons for a notification later than 72 hours.",
            "Write the reasons for the delay in delay_reason.", field="delay_reason"))
    if aware is not None:
        for name in ("notified_at", "people_informed_at", "decided_on"):
            value = h.get(name)
            if value is not None and _before_aware(value, aware):
                out.append(_finding(
                    "TIME-2", "time",
                    f"'{name}' lies before aware_at. Something cannot be done before the organisation "
                    "became aware.",
                    "Correct the time, or aware_at.", field=name))
        result_day = parse_day(h.get("date"))
        if result_day is not None and result_day < aware.date() - timedelta(days=1):
            out.append(_finding(
                "TIME-2", "time",
                "The result is dated before the day the organisation became aware (date, aware_at).",
                "Correct the date of the result, or aware_at.", field="date"))
    result_day = parse_day(h.get("date"))
    if (limit is not None and result_day is not None and result_day > limit.date()
            and h.get("authority") == "notify" and h.get("notified_at") is None
            and not _text(h.get("delay_reason"))):
        out.append(_finding(
            "TIME-2", "time",
            "The result is dated after the 72 hours, the recommendation is to notify, and nothing "
            "was notified. The 72 hours are over.",
            "Notify now, with the reasons for the delay (delay_reason), Art. 33(1).",
            field="notified_at", severity=WARN))
    return out


# --------------------------------------------------------------------------- ROLE-1
@rule(id="ROLE-1", severity=ERR, category="role",
      description="Processor: controller not yet informed (warning); informed before the awareness time.",
      spec_anchor=SPEC)
def processor_rules(head, ctx):
    h = _head(head)
    if h.get("role") != "processor":
        return []
    out = []
    informed = h.get("controller_informed_at")
    if informed == "not_yet":
        out.append(_finding(
            "ROLE-1", "role",
            "The controller has not been informed yet (controller_informed_at: not_yet). The processor "
            "must inform the controller without undue delay after becoming aware (Art. 33(2)).",
            "Inform the controller now, and record the time.", field="controller_informed_at",
            severity=WARN))
        if h.get("status") == "decided":
            out.append(_finding(
                "ROLE-1", "role",
                "The status is 'decided', but the controller has not been informed yet "
                "(controller_informed_at: not_yet). The processor's task is to inform the controller "
                "(Art. 33(2)); it is not done.",
                "Inform the controller and record the time, or set the status back.",
                field="status"))
    aware, moment = parse_aware(h.get("aware_at")), parse_aware(informed)
    if aware is not None and moment is not None and moment < aware:
        out.append(_finding(
            "ROLE-1", "role",
            "controller_informed_at lies before aware_at. The controller cannot have been informed "
            "before the processor became aware.",
            "Correct the time, or aware_at.", field="controller_informed_at"))
    return out


# --------------------------------------------------------------------------- COMPLETE-1
@rule(id="COMPLETE-1", severity=ERR, category="completeness",
      description="A blocking open point, an open risk or an open breach question, but the status is not 'draft'.",
      spec_anchor=SPEC)
def open_matter_means_draft(head, ctx):
    h = _head(head)
    out = []
    if h.get("status") in ("ready_for_decision", "decided"):
        for name in ("authority", "people"):
            if h.get(name) == "open":
                out.append(_finding(
                    "COMPLETE-1", "completeness",
                    f"The status is '{h['status']}', but the recommendation is still open ({name}: open). "
                    "A result that goes to the decision needs a recommendation.",
                    f"Write the recommendation for {name}, or set the status to 'draft'.", field=name))
    what = []
    if _blocking_points(h):
        what.append("a blocking open point")
    if h.get("risk") == "open":
        what.append("an open risk")
    if h.get("personal_data_breach") == "open":
        what.append("an open breach question")
    if not what:
        return out
    if h.get("status") in ("ready_for_decision", "decided"):
        out.append(_finding(
            "COMPLETE-1", "completeness",
            f"The head holds {', '.join(what)}, but the status is '{h['status']}'. With something blocking "
            "still open the result is a draft.",
            "Set the status to 'draft', or settle the open matter first.", field="status"))
    if h.get("decision_authority") == "not_notify":
        out.append(_finding(
            "COMPLETE-1", "completeness",
            f"The head holds {', '.join(what)}, yet records a decision not to notify the authority. "
            "A decision to notify may be taken in a draft (provisional notification, Art. 33(4)); "
            "a decision not to notify may not.",
            "Settle the open matter before deciding not to notify.", field="decision_authority"))
    return out


# --------------------------------------------------------------------------- DECIDE-1
@rule(id="DECIDE-1", severity=ERR, category="decision",
      description="'decided' without who, when and both decisions; a decision without who and when; both decisions filled but not 'decided'; a decision against not notifying or not informing next to a time of notifying or informing.",
      spec_anchor=SPEC)
def decision_record(head, ctx):
    h = _head(head)
    if h.get("role") == "processor":
        return []
    out = []
    has_by, has_on = bool(_text(h.get("decided_by"))), h.get("decided_on") is not None
    auth, ppl = h.get("decision_authority"), h.get("decision_people")
    decision_made = auth not in (None, "open") or ppl not in (None, "open")
    if h.get("status") == "decided":
        missing = []
        if not has_by:
            missing.append("decided_by")
        if not has_on:
            missing.append("decided_on")
        if h.get("personal_data_breach") != "not_a_breach":
            if auth in (None, "open"):
                missing.append("decision_authority")
            if ppl in (None, "open"):
                missing.append("decision_people")
        if missing:
            out.append(_finding(
                "DECIDE-1", "decision",
                "The status is 'decided', but the decision record is incomplete: missing or still open: "
                + ", ".join(missing) + ".",
                "Fill in the decision record, or set the status back.", field=missing[0]))
    elif decision_made and not (has_by and has_on):
        out.append(_finding(
            "DECIDE-1", "decision",
            "A decision is recorded, but not who made it and when (decided_by, decided_on).",
            "Add decided_by and decided_on; the record under Art. 33(5) needs them.", field="decided_by"))
    if (h.get("status") == "ready_for_decision" and auth not in (None, "open")
            and ppl not in (None, "open")):
        out.append(_finding(
            "DECIDE-1", "decision",
            "Both decisions are filled in (decision_authority, decision_people), but the status is "
            "'ready_for_decision'. The controller has decided.",
            "Set the status to 'decided' (with decided_by and decided_on), or take the decisions out.",
            field="status"))
    if auth == "not_notify" and h.get("notified_at") is not None:
        out.append(_finding(
            "DECIDE-1", "decision",
            "The decision is not to notify the authority (decision_authority: not_notify), but a time "
            "of notification is written (notified_at). The two contradict each other.",
            "Correct the decision or remove notified_at.", field="notified_at"))
    if ppl == "not_inform" and h.get("people_informed_at") is not None:
        out.append(_finding(
            "DECIDE-1", "decision",
            "The decision is not to tell the people (decision_people: not_inform), but a time of "
            "information is written (people_informed_at). The two contradict each other.",
            "Correct the decision or remove people_informed_at.", field="people_informed_at"))
    return out


# --------------------------------------------------------------------------- DECIDE-2
def _departs_authority(rec, dec):
    return (rec == "notify" and dec == "not_notify") or (rec == "not_required" and dec == "notify")


def _departs_people(rec, dec):
    return ((rec in _TELL and dec == "not_inform") or (rec == "not_required" and dec in _TELL)
            or (rec == "inform" and dec == "public_communication"))


@rule(id="DECIDE-2", severity=ERR, category="decision",
      description="The decision departs from the recommendation without a reason; with a reason, a decision against the risk stays a warning.",
      spec_anchor=SPEC)
def decision_departs(head, ctx):
    h = _head(head)
    if h.get("role") == "processor":
        return []
    out = []
    reason = bool(_text(h.get("deviation_reason")))
    departs = _departs_authority(h.get("authority"), h.get("decision_authority")) \
        or _departs_people(h.get("people"), h.get("decision_people"))
    if departs and not reason:
        out.append(_finding(
            "DECIDE-2", "decision",
            "The decision departs from the recommendation (authority or people), and no reason is "
            "written (deviation_reason).",
            "Write the reason in deviation_reason, or follow the recommendation.", field="deviation_reason"))
    if reason:
        if h.get("decision_authority") == "not_notify" and h.get("risk") in _RISKY:
            out.append(_finding(
                "DECIDE-2", "decision",
                f"The decision is not to notify the authority although the risk is '{h['risk']}'. A reason is "
                "given; the conflict stays visible.",
                "Check that the reason really excludes a risk to the people (Art. 33(1)); in doubt, notify "
                "(EDPB 9/2022, para. 119).", field="decision_authority", severity=WARN))
        if (h.get("decision_people") == "not_inform" and h.get("risk") == "high_risk"
                and h.get("art34_3_exception") not in ("a", "b")):
            out.append(_finding(
                "DECIDE-2", "decision",
                "The decision is not to tell the people although the risk is high, and no exception "
                "under Art. 34(3)(a) or (b) is recorded ((c) still needs a public communication). "
                "A reason is given; the conflict stays visible.",
                "Check Art. 34(3) and the power of the authority under Art. 34(4); record the exception "
                "if one applies.", field="decision_people", severity=WARN))
    return out


# --------------------------------------------------------------------------- ENISA-1 / ENISA-2
def _expected_level(se):
    if se < 2 - _EPS:
        return "low"
    if se < 3 - _EPS:
        return "medium"
    if se < 4 - _EPS:
        return "high"
    return "very_high"


@rule(id="ENISA-1", severity=ERR, category="enisa",
      description="ENISA aid: SE is not DPC x EI + CB, the level does not fit, or a value is off the ENISA scale.",
      spec_anchor=SPEC)
def enisa_arithmetic(head, ctx):
    h = _head(head)
    e = h.get("enisa")
    if not isinstance(e, dict):
        return []
    dpc, ei, cb, se = (_num(e.get(k)) for k in ("dpc", "ei", "cb", "se"))
    if None in (dpc, ei, cb, se):
        return []
    out = []
    if not any(abs(dpc - s) < _EPS for s in _DPC_SCALE):
        out.append(_finding("ENISA-1", "enisa", f"DPC {dpc:g} is not on the ENISA scale (1, 2, 3 or 4).",
                            "Use a DPC from 1 to 4 as in the ENISA 2013 tables.", field="enisa.dpc"))
    if not any(abs(ei - s) < _EPS for s in _EI_SCALE):
        out.append(_finding("ENISA-1", "enisa", f"EI {ei:g} is not on the ENISA scale (0.25, 0.5, 0.75 or 1).",
                            "Use one of the four EI values.", field="enisa.ei"))
    if not (-_EPS <= cb <= 2 + _EPS) or abs(cb * 4 - round(cb * 4)) > _EPS:
        out.append(_finding("ENISA-1", "enisa",
                            f"CB {cb:g} is not on the ENISA scale (a sum of steps of 0.25, from 0 to 2).",
                            "CB is the sum of confidentiality, integrity, availability (0, 0.25 or 0.5 each) "
                            "and malicious intent (0 or 0.5).", field="enisa.cb"))
    if abs(se - (dpc * ei + cb)) > 1e-6:
        out.append(_finding("ENISA-1", "enisa",
                            f"SE {se:g} is not DPC x EI + CB ({dpc:g} x {ei:g} + {cb:g} = {dpc * ei + cb:g}).",
                            "Recompute: scripts/enisa.py does the arithmetic.", field="enisa.se"))
    if e.get("level") != _expected_level(se):
        out.append(_finding("ENISA-1", "enisa",
                            f"The level '{e.get('level')}' does not fit SE {se:g} "
                            "(below 2 low, 2 to below 3 medium, 3 to below 4 high, 4 or more very_high).",
                            "Use the level that fits SE.", field="enisa.level"))
    return out


@rule(id="ENISA-2", severity=WARN, category="enisa",
      description="ENISA level high or very high next to 'risk: unlikely'.",
      spec_anchor=SPEC)
def enisa_against_risk(head, ctx):
    h = _head(head)
    e = h.get("enisa")
    if isinstance(e, dict) and e.get("level") in ("high", "very_high") and h.get("risk") == "unlikely":
        return [_finding(
            "ENISA-2", "enisa",
            f"The ENISA aid gives the level '{e['level']}', but the risk is 'unlikely'. The aid decides "
            "nothing, but the two should be explained.",
            "Explain the difference in the text, or correct the risk or the ENISA inputs.",
            field="risk", severity=WARN)]
    return []
