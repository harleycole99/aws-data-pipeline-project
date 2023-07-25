resource "aws_lambda_function" "ingestion_lambda" {
#   need to fill in with lambda
  role = aws_iam_role.ingestion_lambda_role.arn

}
