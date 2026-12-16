
# CGE-P Control-to-Code Mapping

## NIST SP 800-53 Revision 5

This document maps security controls to their technical
implementations in the CGE-P capstone.

| Control | Requirement | Implementation | Evidence |
|---|---|---|---|
| AC-3 | Access Enforcement | main.tf - S3 public access block | Terraform configuration |
| AU-3 | Content of Audit Records | monitoring/detection.py | Detection event output |
| AU-6 | Audit Record Review | monitoring/detection.py | Automated event detection |
| CM-6 | Configuration Settings | main.tf - S3 versioning | Terraform configuration |
| SC-28 | Protection of Information at Rest | main.tf - S3 encryption | Encryption configuration |
| SI-4 | System Monitoring | monitoring/detection.py | Detection test results |

## Bidirectional Traceability

### Control to Code

- AC-3 -> main.tf and policies/s3_security.rego
- AU-3 -> monitoring/detection.py and evidence/collect.py
- AU-6 -> monitoring/detection.py and tests/test_detection.py
- CM-6 -> main.tf and policies/s3_security.rego
- SC-28 -> main.tf and policies/s3_security.rego
- SI-4 -> monitoring/detection.py and tests/test_detection.py

### Code to Control

- main.tf -> AC-3, CM-6, SC-28
- policies/s3_security.rego -> AC-3, CM-6, SC-28
- monitoring/detection.py -> AC-3, SC-28, AU-6, SI-4
- evidence/collect.py -> AU-3, AU-6
- tests/test_detection.py -> AC-3, SC-28, SI-4

## Design Rationale

Infrastructure is defined as code to make security
configuration repeatable and reviewable.

OPA policies enforce compliance requirements before
deployment.

Continuous monitoring detects security-relevant changes
without waiting for periodic audits.

Evidence collection provides structured records to support
audit activities.

## Implementation Limitations

This capstone currently demonstrates configuration and
detection logic. Live cloud evidence collection, alert
delivery, and production deployment require additional
AWS integration and validation.
