"""Optional v0.14 course labels travel separately from identity and filtering."""
from copy import deepcopy

import pytest

from stundenplan24_week.model import compact_week_attributes
from stundenplan24_week.view import cached_view
from test_schedule_service import DAY, NOW, lesson, student, result


def view(data):
    return cached_view(data, [DAY.isoformat()], {}, NOW)["weeks"][DAY.isoformat()][0]


def test_label_reaches_view_without_changing_canonical_sensor_or_identity():
    plain = result(student([lesson()]))
    source = student([lesson(subject_label="  NAWI 1  ")])
    before = deepcopy(source)
    data = result(source)
    assert source == before
    stored = data["lessons"][0]
    assert stored["subject_label"] == "NAWI 1"
    assert stored["id"] == plain["lessons"][0]["id"]
    assert stored["subject"] == "Ph" and stored["course_id"] == "10"
    assert data["rows_table"] == plain["rows_table"]
    assert data["daily"]["today"]["subjects"] == plain["daily"]["today"]["subjects"]
    assert data["daily"]["today"]["lessons"][0]["subject_label"] == "NAWI 1"
    assert view(data)["cell_details"]["Mo"][0]["subject_label"] == "NAWI 1"
    assert "cell_details" not in compact_week_attributes(data)["rows_table"][0]


@pytest.mark.parametrize("value", [None, "", "  ", 42, [], {}, "Bad\nLabel", "Bad\rLabel"])
def test_missing_or_malformed_labels_are_ignored(value):
    data = result(student([lesson(subject_label=value)]))
    assert "subject_label" not in data["lessons"][0]
    assert "subject_label" not in view(data)["cell_details"]["Mo"][0]


def test_original_and_parallel_labels_remain_attached_to_their_lessons():
    items = [lesson(subject="Sp", subject_label="WU Klettern", status="changed", changes=["subject"],
                    original={"subject":"NuT", "subject_label":"NAWI 1", "rooms":["R1"], "teachers":[]}),
             lesson("20", subject="D", subject_label="de1")]
    data = result(student(items))
    details = {d["subject"]: d for d in view(data)["cell_details"]["Mo"]}
    assert details["Sp (geändert)"]["subject_label"] == "WU Klettern"
    assert details["Sp (geändert)"]["original"]["subject_label"] == "NAWI 1"
    assert details["D"]["subject_label"] == "de1"
    filtered = result(student(items), {"excluded_course_ids":["10"]})
    assert [d["subject_label"] for d in view(filtered)["cell_details"]["Mo"]] == ["de1"]


def test_cancellation_keeps_status_and_plain_subject():
    data = result(student([lesson(subject="Sp", subject_label="WU Klettern", status="cancelled")]))
    detail = view(data)["cell_details"]["Mo"][0]
    assert detail["subject"] == "Entfällt: Sp"
    assert detail["subject_label"] == "WU Klettern"
    assert data["daily"]["today"]["cancelled_count"] == 1
