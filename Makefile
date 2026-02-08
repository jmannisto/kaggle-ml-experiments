PHONY: init start stop

init:
	mkdir -p ./dags ./logs ./plugins ./config
	cp .env_template .env
	docker compose run airflow-cli airflow config list
	docker-compose up airflow-init

startt:
	docker compose up -d 

stop:
	docker compose down --remove-orphans