# Ingestion cloudwatch log group
resource "aws_cloudwatch_log_group" "ingestion_log_group" {
  name = "/aws/lambda/${var.ingestion_lambda}"
}

# Create the log stream for the Lambda function
resource "aws_cloudwatch_log_stream" "ingestion_log_stream" {
  name           = "ingestion-log-stream"
  log_group_name = aws_cloudwatch_log_group.ingestion_log_group.name
}
