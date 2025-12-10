# Monitoring System – ELK Stack + Docker

Sistema completo de observabilidad basado en Elasticsearch, Logstash y Kibana,
con un microservicio Python que genera logs cada 5 segundos.

## Ejecutar el stack

```bash
docker-compose up -d --build
```

Kibana: http://localhost:5601  
Elasticsearch: http://localhost:9200  

Luego en Kibana:
- Discover
- Índice: `app-logs-*`
