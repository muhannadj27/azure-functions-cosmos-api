variable "subscription_id" {
  type = string
}

variable "location" {
  type    = string
  default = "East US"
}

variable "resource_group_name" {
  type    = string
  default = "rg-functions-cosmos-dev"
}

variable "storage_account_name" {
  type = string
}

variable "function_app_name" {
  type = string
}

variable "cosmos_account_name" {
  type = string
}

variable "cosmos_database_name" {
  type    = string
  default = "appdb"
}

variable "cosmos_container_name" {
  type    = string
  default = "tasks"
}

variable "app_insights_name" {
  type    = string
  default = "appi-functions-cosmos-dev"
}
