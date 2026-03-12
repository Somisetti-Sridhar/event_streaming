Log Producers
 (apps, services)
        │
        ▼
  WebSocket Ingestion
        │
        ▼
   Kafka Log Topic
        │
 ┌──────┴─────────┐
 ▼                ▼
Redis Pub/Sub   NATS Stream
(real-time)     (alerts)
 │                │
 ▼                ▼
WebSocket       Alert Engine
Gateway         (rules)
 │
 ▼
Web Dashboard