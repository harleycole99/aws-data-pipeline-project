resource "aws_s3_bucket" "code_bucket" {
  bucket_prefix = "gooseberry_test_bucket"
  tags = {
    Name = "gooseberry"
  }
}