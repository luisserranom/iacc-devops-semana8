
# Imagen oficial de Nginx basada en Alpine Linux
FROM nginx:alpine

# Copiamos nuestro portal web al directorio público de Nginx
COPY src/ /usr/share/nginx/html/

# Documentamos el puerto HTTP utilizado por Nginx
EXPOSE 80

# Nginx se inicia mediante el comando predeterminado de la imagen
