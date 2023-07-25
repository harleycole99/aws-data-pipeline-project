
data "archive_file" "lambda" {
  type        = "zip"
  source_file = "${path.module}/../src/fake_lambda/demo.py"
  output_path = "${path.module}/../src/fake_lambda/demo.zip"
}
resource "aws_lambda_function" "ingestion_lambda" {
    function_name = var.ingestion_lambda
    role = aws_iam_role.ingestion_lambda_role.arn
    handler       = "demo.handler"
    runtime       = "python3.8"
    filename      = data.archive_file.lambda.output_path

}

# aws logs describe-log-streams --log-group-name /aws/tote-s3-ingestion-lambda 

# this is the arn for the log-group from the lambda triggered from aws website
# arn:aws:logs:eu-west-2:027026634773:log-group:/aws/tote-s3-ingestion-lambda:*
# this is the arn for the log group made via terraform
# arn:aws:logs:eu-west-2:027026634773:log-group:/aws/lambda/tote-s3-ingestion-lambda:*