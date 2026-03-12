terraform {
  required_version = ">= 1.5.0"
  required_providers {
    oci = {
      source  = "oracle/oci"
      version = ">= 5.0"
    }
  }
}

provider "oci" {
  region = var.region
}

resource "oci_core_instance" "rtg" {
  availability_domain = var.availability_domain
  compartment_id      = var.compartment_id
  display_name        = "rtg-mvp"
  shape               = var.shape

  create_vnic_details {
    subnet_id = var.subnet_id
    assign_public_ip = true
  }

  source_details {
    source_type = "image"
    source_id   = var.image_id
  }

  metadata = {
    ssh_authorized_keys = var.ssh_public_key
    user_data = base64encode(<<-EOF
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
}
