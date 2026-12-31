from inspector_service.app import ReportStore


def test_report_summary() -> None:
    store = ReportStore()
    report = store.create("r-1", "demo")
    report.add_finding("missing owner", "low")
    summary = store.render_summary(report)
    assert summary["total_findings"] == 1
    assert summary["by_severity"]["low"] == 1
