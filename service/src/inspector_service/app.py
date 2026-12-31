"""Small in-memory report store used by the Workspace Inspector service."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Report:
    report_id: str
    project: str
    status: str = "pending"
    findings: list[dict[str, Any]] = field(default_factory=list)

    def add_finding(self, title: str, severity: str = "info") -> None:
        self.findings.append({"title": title, "severity": severity})


class ReportStore:
    def __init__(self) -> None:
        self._reports: dict[str, Report] = {}

    def create(self, report_id: str, project: str) -> Report:
        report = Report(report_id=report_id, project=project)
        self._reports[report_id] = report
        return report

    def get(self, report_id: str) -> Report | None:
        return self._reports.get(report_id)

    def list(self) -> list[Report]:
        return list(self._reports.values())

    def render_summary(self, report: Report) -> dict[str, Any]:
        severity_counts: dict[str, int] = {}
        for finding in report.findings:
            severity = finding.get("severity", "info")
            severity_counts[severity] = severity_counts.get(severity, 0) + 1
        return {
            "report_id": report.report_id,
            "project": report.project,
            "status": report.status,
            "total_findings": len(report.findings),
            "by_severity": severity_counts,
        }
