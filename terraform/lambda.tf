
data "archive_file" "lambda" {
  type        = "zip"
  source_file = "${path.module}/../src/ingestion_lambda.py"
  output_path = "${path.module}/../src/ingestion_lambda.zip"
}
resource "aws_lambda_function" "ingestion_lambda" {
    function_name = var.ingestion_lambda
    role = aws_iam_role.ingestion_lambda_role.arn
    handler       = "ingestion_lambda"
    runtime       = "python3.8"
    filename      = data.archive_file.lambda.output_path

}


