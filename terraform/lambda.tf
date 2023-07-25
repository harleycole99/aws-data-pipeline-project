resource "aws_lambda_function" "ingestion_lambda" {
    function_name = "ingestion-lambda"
#   need to fill in with lambda
    role = aws_iam_role.ingestion_lambda_role.arn
    handler       = "demo.handler"
    filename      = "demo.zip"

}


data "archive_file" "lambda" {
  type        = "zip"
  source_file = "${path.module}/../src/fake_lambda.demo.py"
  output_path = "${path.module}/../ser/fake_lambda.demo.zip"
}