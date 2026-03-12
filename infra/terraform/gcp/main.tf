terraform {
  required_version = ">= 1.5.0"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = ">= 5.0"
    }
  }
}

provider "google" {
  project = var.project
  region  = var.region
  zone    = var.zone
}

resource "google_compute_firewall" "rtg" {
  name    = "rtg-mvp-fw"
  network = var.network

  allow {
    protocol = "tcp"
    ports    = ["22", "8000"]
  }

  source_ranges = [var.admin_cidr]
  target_tags   = ["rtg-mvp"]
}

resource "google_compute_instance" "rtg" {
  name         = "rtg-mvp"
  machine_type = var.machine_type
  zone         = var.zone
  tags         = ["rtg-mvp"]

  boot_disk {
    initialize_params {
      image = "projects/ubuntu-os-cloud/global/images/family/ubuntu-2204-lts"
    }
  }

  network_interface {
    network    = var.network
    subnetwork = var.subnetwork
    access_config {}
  }

  metadata_startup_script = <<-EOF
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
}
