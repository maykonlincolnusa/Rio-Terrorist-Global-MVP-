variable "region" {
  type    = string
  default = "us-ashburn-1"
}

variable "compartment_id" {
  type = string
}

variable "availability_domain" {
  type = string
}

variable "subnet_id" {
  type = string
}

variable "shape" {
  type    = string
  default = "VM.Standard.E4.Flex"
}

variable "image_id" {
  type = string
  description = "OCID of the OS image"
}

variable "ssh_public_key" {
  type = string
}

variable "app_repo" {
  type    = string
  default = "https://example.com/your-org/rio-terrorist-global.git"
}

variable "app_ref" {
  type    = string
  default = "main"
}
