
start:
	@docker-compose -f docker-compose.yml up --build

stop:
	@docker-compose -f docker-compose.yml down

test:
	@docker exec server python manage.py test