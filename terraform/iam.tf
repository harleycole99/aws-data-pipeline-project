data "aws_iam_policy_document" "s3_document" {
  statement {

    actions = ["s3:GetObject"]

    resources = [
      "${aws_s3_bucket.gooseberry_bucket.arn}/*",
    ]
  }
}