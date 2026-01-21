# Como usar con docker
docker build --no-cache -t festivos-ree .
docker run -p 8000:8000 festivos-ree

ahora en http://localhost:8080/especiales/{año} podemos obtener los dis especiales publicados por REE
tambien se abre el puerto en nuestra ip con ipconfig se puede ver