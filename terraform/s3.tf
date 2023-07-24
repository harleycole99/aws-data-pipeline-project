resource "aws_s3_bucket" "code_bucket" {
  bucket_prefix = "gooseberry-test-bucket"
  tags = {
    Name = "gooseberry"
  }
}