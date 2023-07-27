
data "archive_file" "lambda" {
  type        = "zip"
  source_file = "${path.module}/../src"
  output_path = "${path.module}/../src"
}
resource "aws_lambda_function" "ingestion_lambda" {
    function_name = var.ingestion_lambda
    role = aws_iam_role.ingestion_lambda_role.arn
    handler       = "ingestion_lambda"
    runtime       = "python3.8"
    filename      = data.archive_file.lambda.output_path

}


