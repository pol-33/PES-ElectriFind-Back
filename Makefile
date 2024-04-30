
start:
	@docker-compose -f docker-compose.yml up -d

stop:
	@docker-compose -f docker-compose.yml down

test:
	@docker exec server python manage.py test

ping:
	@docker exec server python manage.py check
