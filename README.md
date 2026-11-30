# NaturaShop - Projet Cloud Computing

## 1. Présentation du projet

NaturaShop est une application e-commerce dédiée à la vente de produits artisanaux, naturels et cosmétiques.

Le projet utilise une architecture basée sur les microservices et la conteneurisation avec Docker.

## 2. Technologies utilisées

- Python
- Flask
- SQLite
- Docker
- Docker Compose
- Git et GitHub

## 3. Architecture du projet

Le projet contient trois microservices indépendants :

### Catalogue

- Gestion des produits.
- Consultation des produits.
- Ajout de nouveaux produits.
- Port : 8000.
- Base de données : SQLite.

### Commandes

- Gestion des commandes.
- Création et consultation des commandes.
- Communication avec le service Notifications.
- Port : 8001.
- Base de données : SQLite.

### Notifications

- Gestion des notifications.
- Création et consultation des notifications.
- Port : 8002.
- Base de données : SQLite.

## 4. Communication entre les services

Les trois microservices communiquent à travers un réseau Docker personnalisé appelé `naturashop-network`.

Le service Commandes envoie une requête HTTP au service Notifications lorsqu'une nouvelle commande est créée.

## 5. Lancement du projet

Pour construire et démarrer les services :

```bash
docker compose up -d --build
```

Pour vérifier les conteneurs :

```bash
docker compose ps
```

Pour arrêter les services :

```bash
docker compose down
```

## 6. Accès aux services

- Catalogue : http://localhost:8000
- Commandes : http://localhost:8001
- Notifications : http://localhost:8002

## 7. Bases de données

Chaque microservice possède sa propre base de données SQLite et un volume Docker pour assurer la persistance des données.
