resource "aws_s3_bucket" "ingestion_bucket" {
  bucket_prefix = "ingestion-bucket-${var.unique_number}"
  tags = {
    Name = "gooseberry"
  }
}

resource "aws_s3_bucket" "processed_bucket" {
  bucket_prefix = "processed-bucket-${var.unique_number}"
  tags = {
    Name = "gooseberry"
  }
}

resource "aws_s3_bucket" "lambda_bucket" {
  bucket_prefix = "lambda-bucket-${var.unique_number}"
  tags = {
    Name = "gooseberry"
  }
}