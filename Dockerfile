FROM nginx

COPY nginx.conf /etc/nginx/nginx.conf
COPY index.html /usr/share/nginx/html/index.html
COPY favicon-16.png favicon-32.png favicon-180.png favicon.ico /usr/share/nginx/html/
COPY fonts/ /usr/share/nginx/html/fonts/
