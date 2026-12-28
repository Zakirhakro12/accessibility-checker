# Step 1: Node.js turns the React code into plain files.
FROM node:24-slim AS build
WORKDIR /code
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npm run build

# Step 2: nginx, a small web server, gives those files to the browser.
FROM nginx:alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /code/dist /usr/share/nginx/html