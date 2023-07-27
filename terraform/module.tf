# module "lambda_function" {
#   source = "terraform-aws-modules/lambda/aws"

#   function_name = "my-lambda1"
#   description   = "My awesome lambda function"
#   handler       = "ingestion_lambda.ingestion_lambda"
#   runtime       = "python3.11.1"

#   source_path = [
#     "${path.module}/../src",
#     {
#       pip_requirements = "${path.module}/../requirements.txt"
#     }
#   ]

#   tags = {
#     Name = "my-lambda1"
#   }
# }