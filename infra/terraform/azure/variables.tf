variable "resource_group_name" {
  type    = string
  default = "rtg-mvp-rg"
}

variable "location" {
  type    = string
  default = "eastus"
}

variable "subnet_id" {
  type = string
  description = "Existing subnet ID"
}

variable "vm_size" {
  type    = string
  default = "Standard_B2s"
}

variable "admin_username" {
  type    = string
  default = "azureuser"
}

variable "ssh_public_key" {
  type = string
  description = "SSH public key"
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
