# Ingestion cloudwatch log group
resource "aws_cloudwatch_log_group" "ingestion_log_group" {
  name = "/aws/${var.ingestion_lambda}"
}


