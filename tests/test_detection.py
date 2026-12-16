
import unittest

from monitoring.detection import detect_security_violation


class TestComplianceDetection(unittest.TestCase):

    def test_encryption_deletion_detected(self):
        event = {
            "detail": {
                "eventName": "DeleteBucketEncryption",
                "requestParameters": {
                    "bucketName": "evidence"
                }
            }
        }

        result = detect_security_violation(event)

        self.assertIsNotNone(result)
        self.assertEqual(result["control_id"], "SC-28")
        self.assertEqual(result["severity"], "HIGH")

    def test_public_access_change_detected(self):
        event = {
            "detail": {
                "eventName": "DeleteBucketPublicAccessBlock",
                "requestParameters": {
                    "bucketName": "evidence"
                }
            }
        }

        result = detect_security_violation(event)

        self.assertIsNotNone(result)
        self.assertEqual(result["control_id"], "AC-3")

    def test_unrelated_event_ignored(self):
        event = {
            "detail": {
                "eventName": "DescribeInstances"
            }
        }

        result = detect_security_violation(event)

        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
