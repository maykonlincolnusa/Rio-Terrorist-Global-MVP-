output "public_ip" {
  value = google_compute_instance.rtg.network_interface[0].access_config[0].nat_ip
}
