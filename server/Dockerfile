# Dựng từ thư mục gốc của repo: docker build -f server/Dockerfile .
FROM node:24-slim
WORKDIR /ung-dung
COPY public/san-robot-ao/core/ket-qua.js public/san-robot-ao/core/ket-qua.js
COPY server/package.json server/
COPY server/src server/src
COPY server/migrations server/migrations
RUN mkdir -p /du-lieu && chown node:node /du-lieu
USER node
WORKDIR /ung-dung/server
ENV DU_LIEU=/du-lieu CONG=8787
VOLUME /du-lieu
EXPOSE 8787
CMD ["node", "src/may-chu-node.js"]
