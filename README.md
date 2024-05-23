# ElectriFind-Back
## Integrants:
andreu.martin\
alvar.dalda\
ona.vera\
sergi.navarra\
pol.plana\
laia.ferrer.moser\
salvador.moya\
anna.melkumyan

## Comandes per iniciar el servidor
Si teniu Make instal·lat executeu:
```
make start
```
Sinó executeu:
```
docker-compose up --build

NO CAL: docker exec -it ollama ollama run llama3
NO CAL: docker exec -it ollama ollama run phi3

docker cp ./src/chat_app/new.modelfile ollama:/new.modelfile
docker exec -it ollama ollama create electrifind-trini-phi3 --file new.modelfile
docker exec -it ollama ollama run electrifind-trini-phi3

```

## Comandes per aturar el servidor
Si teniu Make instal·lat executeu:
```
make stop
```
Sinó executeu:
```
docker-compose down
```

## FIXED (Should not be necessary anymore): Perquè funcioni chats i missatges s'han de fer migrations seguint els passos següents:
0. Arrencar el servidor
docker-compose up --build

1. Mirar el container id del servidor: 
docker ps

2. Executar
docker exec -it <container_id> python manage.py makemigrations chat_app
docker exec -it <container_id> python manage.py migrate chat_app

3. Comprovar
docker exec -it <container_id> python manage.py showmigrations

4. Parar el servidor i tornar-lo a arrencar
CONTROL-C
docker-compose up --build