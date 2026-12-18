"""Pytest tests for aimcp utilities.

These tests run entirely offline with no external dependencies beyond
Python's standard library. They test the three core functions: generate_note,
summarize_records, and meeting_prep.
"""

import pytest

from aimcp import generate_note, summarize_records, meeting_prep


class TestGenerateNote:
    """Tests for the generate_note function."""

    def test_plain_english_style(self):
        """generate_note with plain-english style produces correct output."""
        client_data = "client: M.F., 45, hypertension, housing instability"
        result = generate_note(client_data, style="plain-english")
        assert "Client Summary" in result
        assert "client: M.F., 45, hypertension, housing instability" in result
        assert "Plan" in result

    def test_bullet_points_preserved(self):
        """Bullet point observations are preserved in the output."""
        client_data = """client: M.F., 45, hypertension, housing instability
- Landlord called: eviction notice posted on door, gives 5 days
- Client says new BP med makes her dizzy in mornings"""
        result = generate_note(client_data, style="plain-english")
        assert "Landlord called" in result
        assert "BP med" in result

    def test_raises_on_unknown_style(self):
        """generate_note raises ValueError for unknown style."""
        with pytest.raises(ValueError, match="Unknown style"):
            generate_note("test data", style="unknown-style")


class TestSummarizeRecords:
    """Tests for the summarize_records function."""

    def test_progress_focus(self):
        """summarize_records with focus=progress returns progress entries."""
        content = """April 3: Met with client. Discussed budgeting challenges.
April 8: Client reports BP more stable, no dizziness this week.
April 12: Progress check: Client feels more organized."""
        result = summarize_records(content, focus="progress")
        assert "progress" in result.lower() or "Met with client" in result

    def test_medications_focus(self):
        """summarize_records with focus=medications returns medication entries."""
        content = """April 8: Client started new blood pressure medication: 10mg daily.
April 20: BP: 132/82. Medication confirmed effective."""
        result = summarize_records(content, focus="medications")
        assert "medication" in result.lower() or "10mg" in result

    def test_all_focus(self):
        """summarize_records with focus=all returns all topic entries."""
        content = """April 3: Met with client. Discussed budgeting challenges.
April 8: Client started new blood pressure medication: 10mg daily."""
        result = summarize_records(content, focus="all")
        assert "progress" in result.lower() or "Met with" in result
        assert "medication" in result.lower() or "10mg" in result

    def test_file_not_found(self):
        """summarize_records returns helpful message when file not found."""
        result = summarize_records("nonexistent-file.txt", focus="progress")
        assert "not found" in result.lower()


class TestMeetingPrep:
    """Tests for the meeting_prep function."""

    def test_basic_agenda(self):
        """meeting_prep generates a basic agenda with cases and topics."""
        cases = ["client-001", "client-002", "client-003"]
        topics = ["care-plan", "referrals"]
        result = meeting_prep(cases, topics)
        assert "client-001" in result
        assert "client-002" in result
        assert "client-003" in result
        assert "care-plan" in result
        assert "referrals" in result
        assert "Meeting Agenda" in result

    def test_single_case(self):
        """meeting_prep works with a single case."""
        cases = ["client-001"]
        topics = ["care-plan"]
        result = meeting_prep(cases, topics)
        assert "client-001" in result
        assert "care-plan" in result

    def test_no_cases_no_topics(self):
        """meeting_prep handles empty cases and topics gracefully."""
        cases = []
        topics = []
        result = meeting_prep(cases, topics)
        assert "no cases specified" in result.lower() or "no topics" in result.lower()