
data "archive_file" "lambda" {
  type        = "zip"
  source_file = "${path.module}/../src/fake_lambda/demo.py"
  output_path = "${path.module}/../src/fake_lambda/demo.zip"
}
resource "aws_lambda_function" "ingestion_lambda" {
    function_name = "ingestion-lambda"
#   need to fill in with lambda
    role = aws_iam_role.ingestion_lambda_role.arn
    handler       = "demo.handler"
    runtime       = "python3.8"
    filename      = data.archive_file.lambda.output_path

}

# aws logs describe-log-streams --log-group-name /aws/tote-s3-ingestion-lambda 