resource "aws_s3_bucket" "ingestion_bucket" {
  bucket_prefix = "ingestion-bucket"
  tags = {
    Name = "gooseberry"
  }
}

resource "aws_s3_bucket" "processed_bucket" {
  bucket_prefix = "processed-bucket"
  tags = {
    Name = "gooseberry"
  }
}

resource "aws_s3_bucket" "lambda_bucket" {
  bucket_prefix = "lambda-bucket"
  tags = {
    Name = "gooseberry"
  }
}