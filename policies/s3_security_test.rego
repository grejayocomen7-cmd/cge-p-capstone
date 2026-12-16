
package main

import rego.v1

test_compliant_bucket if {
    count(deny) == 0 with input as {
        "resource_type": "aws_s3_bucket",
        "resource_name": "evidence",
        "encryption_enabled": true,
        "versioning_enabled": true,
        "public_access_block": true
    }
}

test_unencrypted_bucket_denied if {
    count(deny) == 1 with input as {
        "resource_type": "aws_s3_bucket",
        "resource_name": "evidence",
        "encryption_enabled": false,
        "versioning_enabled": true,
        "public_access_block": true
    }
}

test_public_bucket_denied if {
    count(deny) == 1 with input as {
        "resource_type": "aws_s3_bucket",
        "resource_name": "evidence",
        "encryption_enabled": true,
        "versioning_enabled": true,
        "public_access_block": false
    }
}
