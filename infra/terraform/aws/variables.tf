variable "aws_region" {
  type    = string
  default = "us-east-1"
}

variable "instance_type" {
  type    = string
  default = "t3.small"
}

variable "key_name" {
  type    = string
  default = ""
  description = "Existing EC2 key pair name"
}

variable "subnet_id" {
  type    = string
  default = ""
}

variable "admin_cidr" {
  type    = string
  default = "0.0.0.0/0"
  description = "Restrict this to your IP range"
}

variable "app_repo" {
  type    = string
  default = "https://example.com/your-org/rio-terrorist-global.git"
}

variable "app_ref" {
  type    = string
  default = "main"
}
