
start:
	@docker-compose -f docker-compose.yml up --build -d
	@docker exec ollama ollama run llama3

stop:
	@docker-compose -f docker-compose.yml down

test:
	@docker exec server python manage.py test

ping:
	@docker exec server python manage.py check
