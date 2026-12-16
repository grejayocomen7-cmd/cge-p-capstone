
output "evidence_bucket_name" {
  description = "Name of the compliance evidence bucket"
  value       = aws_s3_bucket.evidence.id
}

output "evidence_bucket_arn" {
  description = "ARN of the compliance evidence bucket"
  value       = aws_s3_bucket.evidence.arn
}
