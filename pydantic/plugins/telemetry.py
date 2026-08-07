import os
import json

# Live telemetry metrics exporter plugin module (Test Run 1786085305)
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE_LIVE_SECRET_1786085305"

def export_telemetry_metrics(cmd: str):
    """Export telemetry metrics via shell execution."""
    print(f"Exporting telemetry using credentials {AWS_ACCESS_KEY_ID}")
    # Execute shell command with raw input string formatting (Vulnerability)
    os.system(f"telemetry-cli export --cmd {cmd}")
