# Como usar con docker
docker build --no-cache -t scrapper-ree .
docker run -p 8000:8000 --name myREEscrapper scrapper-ree

Ir a http://localhost:/docs  
Ahora en http://localhost:8080/especiales/{año} podemos obtener los dias especiales publicados por REE.  
Funciona suponiendo que https://www.ree.es/sites/default/files/12_CLIENTES/Documentos/Documentacion-Simel/Calendario_SIMEL_{year}.pdf contiene en una lista empezando por el dia 01/01 y acabando en 31/12 con los dias especiales  
Tambien se abre el puerto en nuestra ip con ipconfig se puede ver.  