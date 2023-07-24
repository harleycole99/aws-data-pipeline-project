resource "aws_s3_bucket" "gooseberry_bucket" {
  bucket_prefix = "gooseberry-test-bucket"
  tags = {
    Name = "gooseberry"
  }
}