terraform {
  required_version = ">= 1.5.0"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = ">= 3.0"
    }
  }
}

provider "azurerm" {
  features {}
}

resource "azurerm_resource_group" "rtg" {
  name     = var.resource_group_name
  location = var.location
}

resource "azurerm_public_ip" "rtg" {
  name                = "rtg-mvp-pip"
  location            = azurerm_resource_group.rtg.location
  resource_group_name = azurerm_resource_group.rtg.name
  allocation_method   = "Static"
}

resource "azurerm_network_interface" "rtg" {
  name                = "rtg-mvp-nic"
  location            = azurerm_resource_group.rtg.location
  resource_group_name = azurerm_resource_group.rtg.name

  ip_configuration {
    name                          = "ipconfig1"
    subnet_id                     = var.subnet_id
    private_ip_address_allocation = "Dynamic"
    public_ip_address_id          = azurerm_public_ip.rtg.id
  }
}

resource "azurerm_network_security_group" "rtg" {
  name                = "rtg-mvp-nsg"
  location            = azurerm_resource_group.rtg.location
  resource_group_name = azurerm_resource_group.rtg.name

  security_rule {
    name                       = "ssh"
    priority                   = 1001
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "22"
    source_address_prefix      = var.admin_cidr
    destination_address_prefix = "*"
  }

  security_rule {
    name                       = "api"
    priority                   = 1002
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "8000"
    source_address_prefix      = var.admin_cidr
    destination_address_prefix = "*"
  }
}

resource "azurerm_network_interface_security_group_association" "rtg" {
  network_interface_id      = azurerm_network_interface.rtg.id
  network_security_group_id = azurerm_network_security_group.rtg.id
}

resource "azurerm_linux_virtual_machine" "rtg" {
  name                = "rtg-mvp"
  resource_group_name = azurerm_resource_group.rtg.name
  location            = azurerm_resource_group.rtg.location
  size                = var.vm_size
  admin_username      = var.admin_username
  network_interface_ids = [azurerm_network_interface.rtg.id]

  admin_ssh_key {
    username   = var.admin_username
    public_key = var.ssh_public_key
  }

  os_disk {
    caching              = "ReadWrite"
    storage_account_type = "Standard_LRS"
  }

  source_image_reference {
    publisher = "Canonical"
    offer     = "0001-com-ubuntu-server-jammy"
    sku       = "22_04-lts"
    version   = "latest"
  }

  custom_data = base64encode(<<-EOF
    #!/bin/bash
    set -eux
    apt-get update
    apt-get install -y docker.io docker-compose-plugin git
    systemctl enable --now docker
    git clone ${var.app_repo} /opt/rtg
    cd /opt/rtg
    git checkout ${var.app_ref}
    docker compose -f infra/docker/docker-compose.cloud.yml up -d --build
    EOF
  )
}
