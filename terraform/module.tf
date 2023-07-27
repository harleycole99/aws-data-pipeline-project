module "lambda_function" {
  source = "terraform-aws-modules/lambda/aws"

  function_name = "my-lambda1"
  description   = "My awesome lambda function"
  handler       = "ingestion_lambda.ingestion_lambda"
  runtime       = "python3.8"

  source_path = source_path = [
    "${path.module}/../src",
    {
      pip_requirements = "requirements.txt"
    }
  ]

  tags = {
    Name = "my-lambda1"
  }
}