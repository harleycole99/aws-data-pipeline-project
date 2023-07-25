# Ingestion cloudwatch log group NOTE /lambda/ fixed it all!!!!!!
resource "aws_cloudwatch_log_group" "ingestion_log_group" {
  name = "/aws/lambda/${var.ingestion_lambda}"
}

# Create the log stream for the Lambda function
resource "aws_cloudwatch_log_stream" "ingestion_log_stream" {
  name           = "ingestion-log-stream"
  log_group_name = aws_cloudwatch_log_group.ingestion_log_group.name
}

# this is the arn for the log-group from the lambda triggered from aws website
# arn:aws:logs:eu-west-2:027026634773:log-group:/aws/tote-s3-ingestion-lambda:*
# this is the arn for the log group made via terraform
# arn:aws:logs:eu-west-2:027026634773:log-group:/aws/lambda/tote-s3-ingestion-lambda:*