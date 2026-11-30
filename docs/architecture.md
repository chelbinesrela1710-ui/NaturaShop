# NaturaShop - Architecture Diagram

```mermaid
flowchart TD
    A[Client / Utilisateur] --> B[Docker Compose]

    B --> C[Catalogue - Port 8000]
    B --> D[Commandes - Port 8001]

    D -->|HTTP Request| E[Notifications - Port 8002]

    C --> F[(SQLite - Products)]
    D --> G[(SQLite - Orders)]
    E --> H[(SQLite - Notifications)]

    C --- I[Docker Network]
    D --- I
    E --- I
```
