resource "aws_lambda_function" "ingestion_lambda" {
    function_name = "ingestion-lambda"
#   need to fill in with lambda
    role = aws_iam_role.ingestion_lambda_role.arn
    handler       = "demo.handler"
    runtime       = "python3.8"
    filename      = data.archive_file.lambda.output_path

}


data "archive_file" "lambda" {
  type        = "zip"
  source_file = "./terraform/fake_lambda.demo.py"
  output_path = "./terraform/fake_lambda.demo.zip"
}