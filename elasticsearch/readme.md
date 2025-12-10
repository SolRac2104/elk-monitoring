# 📊 Monitoring System – ELK Stack + Docker

Sistema de observabilidad basado en **Elasticsearch, Logstash y Kibana**, complementado con 
un microservicio generador de logs en Python. Ideal para demostrar habilidades en DevOps, 
monitoreo, arquitectura de sistemas y manejo de infra con Docker.

---

## 🚀 Componentes

- **Elasticsearch** → almacenamiento e indexación de logs  
- **Logstash** → ingesta y transformación  
- **Kibana** → visualización y dashboards  
- **App Python** → servicio generador de eventos  

---

## 🧱 Arquitectura

```mermaid
flowchart LR
    APP[Aplicación Python (log generator)] --> LS[Logstash]
    LS --> ES[Elasticsearch]
    ES --> KB[Kibana Dashboard]

    subgraph Docker
        APP
        LS
        ES
        KB
    end

🐳 Levantar el sistema
bash
Copiar código
docker-compose up -d --build
Servicios:

Kibana → http://localhost:5601

Elasticsearch → http://localhost:9200

Logstash escucha en puerto 5044

📡 Ver los logs en Kibana
Abrir Kibana

Ir a Discover

Seleccionar índice:

Copiar código
app-logs-*
Ya podrás ver los eventos enviados por el microservicio.

👨‍💻 Autor
Carlos Medina
Solution Architect • DevOps • Backend Developer

yaml
Copiar código

---

# 🎨 6) Diagrama Mermaid (para README y Notion)

```md
```mermaid
flowchart LR
    APP[Python Log Generator] --> LOGSTASH[Logstash 7.17]
    LOGSTASH --> ES[Elasticsearch 7.17]
    ES --> KIB[Kibana Dashboard]

    subgraph Docker Network
        APP
        LOGSTASH
        ES
        KIB
    end
yaml
Copiar código

---