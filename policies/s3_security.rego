
package main

import rego.v1

deny contains msg if {
    input.resource_type == "aws_s3_bucket"
    not input.encryption_enabled

    msg := sprintf(
        "SC-28 Violation: %s missing encryption",
        [input.resource_name]
    )
}

deny contains msg if {
    input.resource_type == "aws_s3_bucket"
    not input.versioning_enabled

    msg := sprintf(
        "CM-6 Violation: %s missing versioning",
        [input.resource_name]
    )
}

deny contains msg if {
    input.resource_type == "aws_s3_bucket"
    not input.public_access_block

    msg := sprintf(
        "AC-3 Violation: %s missing public access block",
        [input.resource_name]
    )
}
