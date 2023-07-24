variable "unique_number" {
  type    = string
  default = "1158020804995033"
}
variable "lambda1_name" {
  type    = string
  default = "tote-s3-ingestion-zone-lambda"
}
variable "lambda2_name" {
  type    = string
  default = "s3-ingestion-s3-processed-lambda"
}
variable "lambda3_name" {
  type    = string
  default = "s3-warehouse-lambda"
}