resource "aws_lambda_function" "ingestion_lambda" {
    function_name = "ingestion-lambda"
#   need to fill in with lambda
    role = aws_iam_role.ingestion_lambda_role.arn

}
