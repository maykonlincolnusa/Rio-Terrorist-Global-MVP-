variable "project" {
  type = string
}

variable "region" {
  type    = string
  default = "us-central1"
}

variable "zone" {
  type    = string
  default = "us-central1-a"
}

variable "network" {
  type    = string
  default = "default"
}

variable "subnetwork" {
  type    = string
  default = "default"
}

variable "machine_type" {
  type    = string
  default = "e2-medium"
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
