"""Consistency rules on the head. Each checks that something is present and
agrees with something else. None says what the law requires in the case.

Findings-based, never raise. Every getter degrades safely: a wrong shape at a
field is SCHEMA-1's finding, these rules just skip what they cannot read.
"""
from ..counts import whole_number
from ..findings import Finding
from ..registry import rule

SPEC = "references/result-format.md#what-the-check-program-reports"
_GO_AHEAD = ("proceed", "proceed_with_conditions")  # tuples, not sets: safe for unhashable bad input
_AGAINST = ("against_whole", "against_part")


def _head(head):
    return head if isinstance(head, dict) else {}


def _text(value) -> str:
    return value.strip() if isinstance(value, str) else ""


def _count(value):
    return len(value) if isinstance(value, list) else 0


def _stops(h):
    stops = h.get("stops")
    return [x for x in stops if _text(x)] if isinstance(stops, list) else []


def _blocking_points(h):
    points = h.get("open_points")
    return [p for p in points if isinstance(p, dict) and p.get("blocking") is True] \
        if isinstance(points, list) else []


def _exception_with_reason(h) -> bool:
    """The Art. 35(10) exception is relied on and a written reason is given."""
    return h.get("art35_10_exception") == "applies" and bool(_text(h.get("no_reason")))


def _finding(rule_id, category, message, hint, field=None, severity="rejection"):
    return Finding(rule_id=rule_id, category=category, severity=severity,
                   message=message, spec_anchor=SPEC, fix_hint=hint, field=field)


@rule(id="THRESH-1", severity="rejection", category="threshold",
      description="A case listed in Art. 35(3) is marked, but the assessment is 'not_required'.",
      spec_anchor=SPEC)
def art35_3_case_not_required(head, ctx):
    h = _head(head)
    if h.get("art35_3_case") == "applies" and h.get("assessment_required") == "not_required":
        if _exception_with_reason(h):
            return [_finding(
                "THRESH-1", "threshold",
                "The head marks a case listed in Art. 35(3) and says the assessment is not required, "
                "relying on the exception of Art. 35(10) with a written reason. This holds only if "
                "all five conditions of Art. 35(10) are shown in the file.",
                "Check that all five conditions are shown (law, its adoption assessment, no new assessment "
                "required by the Member State); if any is missing, set assessment_required to 'open' "
                "and make the open point blocking.", field="art35_10_exception", severity="warning")]
        return [_finding(
            "THRESH-1", "threshold",
            "The head marks a case listed in Art. 35(3) (art35_3_case: applies), but also says the "
            "assessment is not required. These two statements contradict each other.",
            "Correct whichever statement is wrong: either the Art. 35(3) case does not apply, or "
            "assessment_required must be 'required'.", field="assessment_required")]
    return []


@rule(id="THRESH-2", severity="rejection", category="threshold",
      description="A match on the applicable national list is marked, but the assessment is 'not_required'.",
      spec_anchor=SPEC)
def national_list_match_not_required(head, ctx):
    h = _head(head)
    if h.get("national_list_match") == "match" and h.get("assessment_required") == "not_required":
        if _exception_with_reason(h):
            return [_finding(
                "THRESH-2", "threshold",
                "The head marks a match on the national list (of the competent authority) and says the assessment is "
                "not required, relying on the exception of Art. 35(10) with a written reason. This holds only if "
                "all five conditions of Art. 35(10) are shown in the file.",
                "Check that all five conditions are shown (law, its adoption assessment, no new assessment "
                "required by the Member State); if any is missing, set assessment_required to 'open' "
                "and make the open point blocking.", field="art35_10_exception", severity="warning")]
        return [_finding(
            "THRESH-2", "threshold",
            "The head marks a match on the national list of the competent authority (national_list_match: match), "
            "but also says the assessment is not required. These two statements contradict each other.",
            "Correct whichever statement is wrong: either there is no match on the list, or "
            "assessment_required must be 'required'.", field="assessment_required")]
    return []


@rule(id="OPEN-1", severity="rejection", category="threshold",
      description="'not_required' while the national list match or the Art. 35(3) case is still 'open'.",
      spec_anchor=SPEC)
def not_required_with_open_point(head, ctx):
    h = _head(head)
    if h.get("assessment_required") != "not_required":
        return []
    names = [f for f in ("national_list_match", "art35_3_case") if h.get(f) == "open"]
    if not names:
        return []
    what = " and ".join(f"{f}: open" for f in names)
    if _exception_with_reason(h):
        return [_finding(
            "OPEN-1", "threshold",
            f"The head says the assessment is not required while {what}, relying on the exception of "
            "Art. 35(10) with a written reason. This holds only if all five conditions of "
            "Art. 35(10) are shown in the file.",
            "Check that all five conditions are shown (law, its adoption assessment, no new assessment "
            "required by the Member State); if any is missing, set assessment_required to 'open' "
            "and make the open point blocking.", field=names[0], severity="warning")]
    return [_finding(
        "OPEN-1", "threshold",
        f"The head says the assessment is not required, but {what}: the point is not settled yet. "
        "Until it is settled the outcome is 'open' or 'required'.",
        "Settle the point, or set assessment_required to 'open' (or 'required').", field=names[0])]


@rule(id="CONSEQ-1", severity="rejection", category="threshold",
      description="'not_required' with two or more criteria met needs a written reason "
                  "(no reason: error; with a reason: warning).",
      spec_anchor=SPEC)
def two_criteria_not_required(head, ctx):
    h = _head(head)
    n = _count(h.get("criteria_met"))
    if h.get("assessment_required") != "not_required" or n < 2:
        return []
    if _text(h.get("no_reason")):
        return [_finding(
            "CONSEQ-1", "threshold",
            f"The assessment is marked not required although {n} criteria are met. A written reason "
            "is given (no_reason). The reason deserves a second look.",
            "Check that the reason really explains why the criteria do not lead to a high risk.",
            field="no_reason", severity="warning")]
    return [_finding(
        "CONSEQ-1", "threshold",
        f"The assessment is marked not required although {n} criteria are met, and no written "
        "reason is given.",
        "Write the reason in no_reason, or change assessment_required.", field="no_reason")]


@rule(id="COMPLETE-1", severity="rejection", category="completeness",
      description="A blocking open point, or an open question whether a high risk remains, "
                  "means the status must be 'draft'.",
      spec_anchor=SPEC)
def not_draft_with_blocking_gap(head, ctx):
    h = _head(head)
    if h.get("status") == "draft" or h.get("status") is None:
        return []
    out = []
    points = h.get("open_points")
    blocking = [p for p in points if isinstance(p, dict) and p.get("blocking") is True] \
        if isinstance(points, list) else []
    if blocking:
        out.append(_finding(
            "COMPLETE-1", "completeness",
            f"The status is '{h.get('status')}', but {len(blocking)} open point(s) are marked blocking "
            f"(for example: {_text(blocking[0].get('text'))!r}). A blocking open point means the "
            "result is still a draft.",
            "Either resolve the blocking open point(s), or set the status to 'draft'.",
            field="status"))
    if h.get("high_risk_remains") == "open":
        out.append(_finding(
            "COMPLETE-1", "completeness",
            f"The status is '{h.get('status')}', but the question whether a high risk remains is still "
            "open (high_risk_remains: open). The result is still a draft.",
            "Answer the residual-risk question, or set the status to 'draft'.", field="status"))
    return out


@rule(id="RISK-1", severity="rejection", category="risk",
      description="A high risk remains, but the recommendation is 'proceed' or 'proceed_with_conditions'.",
      spec_anchor=SPEC)
def high_risk_remains_but_proceed(head, ctx):
    h = _head(head)
    if h.get("high_risk_remains") == "remains" and h.get("recommendation") in _GO_AHEAD:
        return [_finding(
            "RISK-1", "risk",
            f"The head says a high risk remains after the measures, but the recommendation is "
            f"'{h.get('recommendation')}'. If a high risk remains, the recommendation is to consult "
            "the authority before starting, or to redesign or abandon.",
            "Change the recommendation to 'consult_authority' or 'redesign_or_abandon', or correct "
            "high_risk_remains.", field="recommendation")]
    return []


@rule(id="RISK-2", severity="rejection", category="risk",
      description="The residual question is still open, but the recommendation is plain 'proceed'.",
      spec_anchor=SPEC)
def residual_open_but_plain_proceed(head, ctx):
    h = _head(head)
    if h.get("high_risk_remains") == "open" and h.get("recommendation") == "proceed":
        return [_finding(
            "RISK-2", "risk",
            "The question whether a high risk remains is still open (high_risk_remains: open), but "
            "the recommendation is plain 'proceed'. While the question is open the result is a draft "
            "and the recommendation is provisional, never plain 'proceed'.",
            "Set the recommendation to 'proceed_with_conditions' (or stricter) and write it as "
            "provisional, or answer the residual-risk question.", field="recommendation")]
    return []


@rule(id="MIT-1", severity="rejection", category="risk",
      description="Measures relied on are not yet in place, but the recommendation is plain 'proceed'.",
      spec_anchor=SPEC)
def measures_missing_but_plain_proceed(head, ctx):
    h = _head(head)
    n = whole_number(h.get("measures_not_in_place"))
    if n is not None and n > 0 and h.get("recommendation") == "proceed":
        return [_finding(
            "MIT-1", "risk",
            f"{n} measure(s) the assessment relies on are not yet in place, but the recommendation "
            "is plain 'proceed'. Each such measure is a condition before the start.",
            "Set the recommendation to 'proceed_with_conditions' (or stricter), or correct "
            "measures_not_in_place.", field="recommendation")]
    return []


@rule(id="RISK-3", severity="rejection", category="risk",
      description="Plain 'proceed' next to a stop or a blocking open point.",
      spec_anchor=SPEC)
def plain_proceed_with_stop_or_blocking_point(head, ctx):
    h = _head(head)
    if h.get("recommendation") != "proceed":
        return []
    stops, blocking = _stops(h), _blocking_points(h)
    if not stops and not blocking:
        return []
    what = []
    if stops:
        what.append(f"{len(stops)} stop(s)")
    if blocking:
        what.append(f"{len(blocking)} blocking open point(s)")
    return [_finding(
        "RISK-3", "risk",
        f"The recommendation is plain 'proceed', but the head also lists {' and '.join(what)}. A stop is "
        "something to settle before the start and a blocking open point can change the outcome, so a "
        "plain 'proceed' contradicts them.",
        "Set the recommendation to 'proceed_with_conditions' (or stricter), or settle the stop(s) and "
        "blocking open point(s) first.", field="recommendation")]


def _goes_ahead(h) -> bool:
    return h.get("decision") in _GO_AHEAD or h.get("officer_advice_followed") == "not_followed"


@rule(id="OFFICER-1", severity="rejection", category="officer",
      description="The officer advised against and the controller goes ahead, but the reason "
                  "or the decider is missing.",
      spec_anchor=SPEC)
def against_officer_needs_reason_and_decider(head, ctx):
    h = _head(head)
    if h.get("officer_advice") not in _AGAINST or not _goes_ahead(h):
        return []
    needed = (("deviation_reason", "a written reason"), ("decided_by", "the name of who decided"))
    missing = [(name, label) for name, label in needed if not _text(h.get(name))]
    if not missing:
        return []
    need = " and ".join(label for _, label in missing)
    names = " and ".join(name for name, _ in missing)
    return [_finding(
        "OFFICER-1", "officer",
        "The data protection officer advised against (in whole or in part) and the controller goes "
        f"ahead. The result is missing {need}. The advice is no veto, but going ahead against it "
        "must be reasoned and signed by a named person.",
        f"Fill in {names}.", field=missing[0][0])]


@rule(id="OFFICER-2", severity="rejection", category="officer",
      description="A full result that is no longer a draft, but the officer's advice has not been asked for.",
      spec_anchor=SPEC)
def advice_not_asked_but_not_draft(head, ctx):
    h = _head(head)
    if h.get("mode") == "full" and h.get("status") in ("ready_for_decision", "decided") \
            and h.get("officer_advice") == "not_asked":
        return [_finding(
            "OFFICER-2", "officer",
            f"The status is '{h.get('status')}', but the data protection officer's advice has not "
            "been asked for yet (officer_advice: not_asked). The advice has to be obtained first "
            "(or the result is still a draft).",
            "Ask the officer, record the advice, or set the status to 'draft'. If no officer is "
            "designated, use 'none_designated'.", field="officer_advice")]
    return []


@rule(id="DECIDE-1", severity="rejection", category="decision",
      description="Status 'decided', but the decision, who decided, or the date is missing.",
      spec_anchor=SPEC)
def decided_without_record(head, ctx):
    h = _head(head)
    if h.get("status") != "decided":
        return []
    missing = []
    if h.get("decision") in (None, "open"):
        missing.append("decision (it is still 'open' or absent)")
    if not _text(h.get("decided_by")):
        missing.append("decided_by")
    if not _text(h.get("decided_on")):
        missing.append("decided_on")
    if not missing:
        return []
    return [_finding(
        "DECIDE-1", "decision",
        "The status is 'decided', but the decision record is incomplete. Missing: "
        + ", ".join(missing) + ".",
        "Fill in the missing fields, or set the status back to 'ready_for_decision'.",
        field="status")]


@rule(id="REVIEW-1", severity="warning", category="decision",
      description="A full result has no review date.", spec_anchor=SPEC)
def full_without_review_date(head, ctx):
    h = _head(head)
    if h.get("mode") == "full" and not _text(h.get("review_date")):
        return [_finding(
            "REVIEW-1", "decision",
            "The result has no review date. Twelve months is a usual proposal, marked as the "
            "organisation's own standard.",
            "Add review_date (and review_is_internal_standard: true if it is only the own standard).",
            field="review_date", severity="warning")]
    return []


@rule(id="OFFICER-3", severity="rejection", category="officer",
      description="An advice date or 'followed' value, but no advice exists (none designated or not asked).",
      spec_anchor=SPEC)
def advice_details_without_advice(head, ctx):
    h = _head(head)
    if h.get("officer_advice") not in ("none_designated", "not_asked"):
        return []
    set_fields = [f for f in ("officer_advice_date", "officer_advice_followed") if h.get(f) is not None]
    if not set_fields:
        return []
    return [_finding(
        "OFFICER-3", "officer",
        f"The officer's advice is '{h.get('officer_advice')}', so there is no advice, but the head gives "
        f"{' and '.join(set_fields)}. A date or a 'followed' value only makes sense for advice that was given.",
        f"Remove {' and '.join(set_fields)}, or correct officer_advice if advice was in fact given.",
        field=set_fields[0])]


@rule(id="OFFICER-4", severity="warning", category="officer",
      description="German non-public body, assessment required, no officer designated.",
      spec_anchor=SPEC)
def german_required_assessment_no_officer(head, ctx):
    h = _head(head)
    countries = h.get("countries")
    if not (isinstance(countries, list) and "DE" in countries and h.get("body_type") == "non_public"
            and h.get("assessment_required") == "required" and h.get("officer_advice") == "none_designated"):
        return []
    return [_finding(
        "OFFICER-4", "officer",
        "Germany is concerned, the body is non-public, an assessment is required, and no data protection "
        "officer is designated. Section 38(1) sentence 2 BDSG names a duty to designate one for processing "
        "that is subject to an assessment, whatever the number of staff.",
        "Check the duty to designate (s. 38(1) sentence 2 BDSG) and record the result in the open points; "
        "if an officer is designated, correct officer_advice.", field="officer_advice", severity="warning")]


_FULL_ONLY = ("recommendation", "decision", "high_risk_remains", "measures_not_in_place",
              "decided_by", "decided_on", "deviation_reason", "decision_reason")


@rule(id="MODE-1", severity="rejection", category="schema",
      description="Fields of the full mode in a question or threshold result.",
      spec_anchor="references/result-format.md#2-the-head")
def full_fields_outside_full_mode(head, ctx):
    h = _head(head)
    if h.get("mode") not in ("question", "threshold"):
        return []
    present = [f for f in _FULL_ONLY if f in h]
    if not present:
        return []
    return [_finding(
        "MODE-1", "schema",
        f"A {h.get('mode')} result has fields that belong to the full mode only: {', '.join(present)}. "
        "A threshold or question result gives no recommendation, residual-risk answer or decision.",
        f"Remove {', '.join(present)} from the head, or change the mode to 'full' if this is a full "
        "assessment.", field=present[0])]


@rule(id="THRESH-3", severity="rejection", category="threshold",
      description="An Art. 35(3) case or a list match is marked, the exception is not relied on, "
                  "but the outcome is 'open'.",
      spec_anchor=SPEC)
def trigger_found_but_outcome_open(head, ctx):
    h = _head(head)
    if h.get("assessment_required") != "open" or h.get("art35_10_exception") == "applies":
        return []
    names = [f"{f}: {v}" for f, v in (("art35_3_case", "applies"), ("national_list_match", "match"))
             if h.get(f) == v]
    if not names:
        return []
    return [_finding(
        "THRESH-3", "threshold",
        f"The head marks {' and '.join(names)}, which makes an assessment required, but "
        "assessment_required is still 'open'. Only the Art. 35(10) exception, relied on with its "
        "conditions shown, can change that.",
        "Set assessment_required to 'required', or correct the case or list value; or rely on the "
        "Art. 35(10) exception with art35_10_exception and a written no_reason.",
        field="assessment_required")]


@rule(id="THRESH-4", severity="rejection", category="threshold",
      description="The Art. 35(10) exception is relied on without a written reason.",
      spec_anchor=SPEC)
def exception_without_reason(head, ctx):
    h = _head(head)
    if h.get("art35_10_exception") != "applies" or _text(h.get("no_reason")):
        return []
    return [_finding(
        "THRESH-4", "threshold",
        "The head relies on the Art. 35(10) exception (art35_10_exception: applies) but gives no written "
        "reason in no_reason. The reason has to name the law, its provision and the impact assessment "
        "made when it was adopted, so that all five conditions can be seen.",
        "Write the reason in no_reason, or remove art35_10_exception.", field="no_reason")]


@rule(id="THRESH-5", severity="warning", category="threshold",
      description="'not_required' while no national list was read.",
      spec_anchor=SPEC)
def not_required_without_list_read(head, ctx):
    h = _head(head)
    if h.get("assessment_required") == "not_required" and h.get("national_list_match") == "not_checked":
        return [_finding(
            "THRESH-5", "threshold",
            "The assessment is marked not required, but no national list was read "
            "(national_list_match: not_checked). A result of 'not required' rests on a list that was "
            "not looked at.",
            "Check the list and record the result, or say in the open points why no list applies.",
            field="national_list_match", severity="warning")]
    return []


_NO_GO_RECOMMENDATIONS = ("consult_authority", "redesign_or_abandon")


@rule(id="DECIDE-2", severity="rejection", category="decision",
      description="The decision goes ahead although a high risk remains, against a recommendation to "
                  "consult or redesign, or as plain 'proceed' with measures missing; "
                  "error without decision_reason, warning with one.",
      spec_anchor=SPEC)
def decision_against_the_head(head, ctx):
    h = _head(head)
    decision = h.get("decision")
    if decision not in _GO_AHEAD:
        return []
    conflicts = []
    if h.get("high_risk_remains") == "remains":
        conflicts.append("a high risk remains (high_risk_remains: remains)")
    if h.get("recommendation") in _NO_GO_RECOMMENDATIONS:
        conflicts.append(f"the recommendation is '{h.get('recommendation')}'")
    n = whole_number(h.get("measures_not_in_place"))
    if decision == "proceed" and n is not None and n > 0:
        conflicts.append(f"{n} measure(s) relied on are not yet in place")
    if not conflicts:
        return []
    what = "; ".join(conflicts)
    if _text(h.get("decision_reason")):
        return [_finding(
            "DECIDE-2", "decision",
            f"The decision is '{decision}' although {what}. A reason is given (decision_reason). The "
            "conflict stays visible in the result: where a high risk remains, Art. 36(1) requires "
            "consultation of the authority before the processing.",
            "Check that the reason answers the conflict and that the controller, not this result, took "
            "the decision.", field="decision_reason", severity="warning")]
    return [_finding(
        "DECIDE-2", "decision",
        f"The decision is '{decision}' although {what}. No written reason is given (decision_reason). "
        "The decision is the controller's, but a go-ahead against the head must be reasoned.",
        "Write the reason in decision_reason, or correct the decision or the recommendation.",
        field="decision_reason")]


@rule(id="DECIDE-3", severity="rejection", category="decision",
      description="A decision is recorded but the status is not 'decided'.",
      spec_anchor=SPEC)
def decision_without_status_decided(head, ctx):
    h = _head(head)
    if h.get("decision") in (None, "open") or h.get("status") in (None, "decided"):
        return []
    return [_finding(
        "DECIDE-3", "decision",
        f"A decision is recorded (decision: {h.get('decision')}), but the status is '{h.get('status')}'. "
        "A recorded decision means the status is 'decided'.",
        "Set the status to 'decided' and fill in decided_by and decided_on, or set decision to 'open'.",
        field="status")]
