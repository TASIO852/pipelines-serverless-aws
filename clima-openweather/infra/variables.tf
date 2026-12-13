variable "aws_region" { default = "us-east-1" }
variable "project_name" { default = "clima-pipeline" }
variable "environment" { default = "dev" }
variable "email_alerta" { description = "Seu email para o budget" }
variable "openweather_api_key" { description = "Sua chave da API OpenWeather" }
variable "db_user" { default = "admin" }
variable "db_password" { sensitive = true }variable "allowed_cidr_blocks" {
  description = "IPs que podem acessar o Postgres (ex.: [\"203.0.113.10/32\"]). Nunca 0.0.0.0/0."
  type        = list(string)
}
variable "rds_publicly_accessible" {
  description = "Deixa o RDS com IP público. Use true só durante a demo e com allowed_cidr_blocks restrito."
  type        = bool
  default     = false
}
