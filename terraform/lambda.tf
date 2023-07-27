
data "archive_file" "lambda" {
  type        = "zip"
  source_path = [
    "${path.module}/../src",
    {
      pip_requirements = "requirements.txt"
    }
  ]

  output_path = "${path.module}/../src/lambda.zip"
}
resource "aws_lambda_function" "ingestion_lambda" {
  function_name = var.ingestion_lambda
  role = aws_iam_role.ingestion_lambda_role.arn
  handler       = "ingestion_lambda.ingestion_lambda"
  runtime       = "python3.8"
  filename      = data.archive_file.lambda.output_path
  # is the below ok security 
  environment {
    variables = {
      PGURL= "nc-data-eng-totesys-production.chpsczt8h1nu.eu-west-2.rds.amazonaws.com",
      PGPORT= "5432"
      PGDATABASE= "totesys"
      PGUSER= "project_user_4"
      PGPASSWORD="0PVAiwEciod5Iq5XGmBsUmPv"
    }
  }
}


#test