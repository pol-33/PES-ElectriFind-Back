
start:
	@docker-compose -f docker-compose.yml up --build

stop:
	@docker-compose -f docker-compose.yml down

test:
	@docker-compose -f docker-compose.test.yml up --build