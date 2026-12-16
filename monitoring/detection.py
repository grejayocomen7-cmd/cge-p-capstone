
"""
CGE-P Continuous Compliance Monitoring
NIST SP 800-53: AC-3, AU-6, SI-4
"""

import json
from datetime import datetime, timezone


def detect_security_violation(event):
    """Detect potentially non-compliant S3 configuration changes."""

    detail = event.get("detail", {})
    event_name = detail.get("eventName", "")

    monitored_events = {
        "PutBucketPublicAccessBlock",
        "DeleteBucketPublicAccessBlock",
        "PutBucketEncryption",
        "DeleteBucketEncryption",
    }

    if event_name not in monitored_events:
        return None

    return {
        "control_id": "AC-3" if "PublicAccess" in event_name else "SC-28",
        "severity": "HIGH",
        "event": event_name,
        "resource": detail.get("requestParameters", {}).get(
            "bucketName", "unknown"
        ),
        "detected_at": datetime.now(timezone.utc).isoformat(),
        "status": "REQUIRES_REVIEW",
    }


if __name__ == "__main__":
    sample_event = {
        "detail": {
            "eventName": "DeleteBucketEncryption",
            "requestParameters": {
                "bucketName": "evidence"
            },
        }
    }

    result = detect_security_violation(sample_event)

    print(json.dumps(result, indent=2))
