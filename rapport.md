# Rapport du mini-projet Cloud Computing

## 1. Présentation du projet

Le projet **NaturaShop** consiste à développer une petite application e-commerce spécialisée dans la vente de produits naturels et artisanaux.

L'application est basée sur une architecture en microservices. Chaque service possède une fonction précise et communique avec les autres services à travers le réseau Docker.

## 2. Objectifs du projet

Les principaux objectifs sont :

- Comprendre l'architecture microservices.
- Développer des services avec Flask.
- Conteneuriser les applications avec Docker.
- Utiliser Docker Compose pour gérer plusieurs conteneurs.
- Assurer la communication entre les services.
- Assurer la persistance des données avec SQLite.

## 3. Technologies utilisées

- **Python :** langage de programmation.
- **Flask :** développement des API REST.
- **Docker :** création et exécution des conteneurs.
- **Docker Compose :** gestion des différents services.
- **SQLite :** stockage des données.
- **HTTP :** communication entre les microservices.

## 4. Architecture du projet

Le projet est composé de trois microservices indépendants :

![Architecture Microservices](docs/architecture.png)

### 4.1 Service Catalogue

- Port : 8000
- Permet de consulter les produits.
- Permet d'ajouter de nouveaux produits.
- Stocke les produits dans une base de données SQLite.

### 4.2 Service Commandes

- Port : 8001
- Permet de consulter les commandes.
- Permet d'ajouter une nouvelle commande.
- Communique avec le service Notifications après la création d'une commande.
- Stocke les commandes dans SQLite.

### 4.3 Service Notifications

- Port : 8002
- Reçoit les notifications envoyées par le service Commandes.
- Enregistre et affiche les notifications.
- Utilise SQLite pour conserver les données.

## 5. Conteneurisation avec Docker

Chaque microservice possède son propre fichier Dockerfile et son fichier requirements.txt.

Le fichier docker-compose.yml permet de lancer les trois services ensemble.

Commande utilisée :

```bash
docker compose up -d --build
```

Pour vérifier l'état des conteneurs :

```bash
docker compose ps
```

## 6. Communication entre les services

Lorsqu'un utilisateur ajoute une commande, le service Commandes envoie automatiquement une requête HTTP POST au service Notifications.

Le service Notifications reçoit cette requête et enregistre la notification dans sa base de données.

Cette communication est réalisée à travers le réseau Docker `naturashop-network`.

## 7. Persistance des données

Le projet utilise SQLite pour stocker les données des trois services.

Les volumes Docker permettent de conserver les données même après le redémarrage des conteneurs.

Les données sont organisées comme suit :

- Catalogue : produits.
- Commandes : commandes.
- Notifications : notifications.

## 8. Tests réalisés

Plusieurs tests ont été effectués :

- Consultation de la liste des produits.
- Ajout d'un nouveau produit.
- Consultation des commandes.
- Création d'une nouvelle commande.
- Envoi automatique d'une notification après une commande.
- Consultation des notifications.
- Vérification de la persistance des données après redémarrage des conteneurs.
- Vérification du fonctionnement des trois conteneurs.

# PARTIE 1 : Diagnostic et stratégie Cloud

## 1.1 Analyse de l'existant

La PME étudiée est spécialisée dans la vente en ligne de produits artisanaux, notamment les cosmétiques naturels, les huiles essentielles et les savons.

Actuellement, son infrastructure informatique présente plusieurs limites :

- Le site e-commerce est hébergé sur un seul serveur physique.
- La base de données MySQL est installée localement.
- Les sauvegardes sont effectuées manuellement.
- L'infrastructure rencontre des difficultés lors des pics de trafic.
- Les pannes peuvent entraîner l'indisponibilité du site.
- L'infrastructure est difficile à maintenir et à faire évoluer.

### Besoins fonctionnels

- Consulter et gérer les produits.
- Enregistrer et gérer les commandes.
- Envoyer des notifications aux clients.
- Stocker les données de manière organisée.

### Besoins non fonctionnels

- Disponibilité des services.
- Sécurité des données.
- Performance et rapidité.
- Évolutivité de l'infrastructure.
- Facilité de maintenance.
- Persistance des données.

## 1.2 Comparaison des modèles de déploiement Cloud

| Modèle        | Avantages                                         | Inconvénients                              |
| ------------- | ------------------------------------------------- | ------------------------------------------ |
| Cloud Public  | Coût réduit au départ, évolutivité, disponibilité | Dépendance au fournisseur, contrôle limité |
| Cloud Privé   | Contrôle élevé, sécurité personnalisée            | Coût élevé, maintenance nécessaire         |
| Cloud Hybride | Combine flexibilité et contrôle                   | Gestion plus complexe                      |

### Recommandation

Pour cette PME, nous recommandons le Cloud Public.

Ce modèle permet de réduire les coûts liés à l'achat et à la maintenance des serveurs physiques. Il offre également une meilleure évolutivité pour accompagner l'augmentation du nombre de clients et des commandes.

## 1.3 Comparaison des modèles de services Cloud

| Modèle | Description                                             | Utilisation possible                  |
| ------ | ------------------------------------------------------- | ------------------------------------- |
| SaaS   | Logiciel accessible via Internet                        | Gestion commerciale                   |
| PaaS   | Plateforme pour développer et déployer des applications | Déploiement des API Flask             |
| IaaS   | Infrastructure informatique à la demande                | Serveurs virtuels                     |
| FaaS   | Exécution de fonctions à la demande                     | Traitement ponctuel des notifications |
| DBaaS  | Base de données gérée par un fournisseur                | Gestion des données clients           |
| BMaaS  | Services de supervision et de gestion métier            | Suivi des activités de l'entreprise   |

### Choix recommandés

- **PaaS :** pour faciliter le déploiement et la gestion des applications.
- **DBaaS :** pour simplifier la gestion et la sauvegarde des bases de données.
- **SaaS :** pour utiliser des logiciels de gestion accessibles en ligne.
- **IaaS :** pour disposer de ressources informatiques évolutives.
- **FaaS :** pour exécuter certaines tâches automatiquement.
- **BMaaS :** pour faciliter le suivi et la gestion des activités métier.

Ces modèles peuvent être combinés selon les besoins de la PME.

# PARTIE 2 : Mise en place de l'environnement Docker

## 2.1 Installation de Docker Desktop

Nous avons installé Docker Desktop sur notre ordinateur afin de créer et gérer des conteneurs.

Après l'installation, nous avons vérifié que Docker fonctionne correctement à l'aide de la commande :

```bash
docker --version
```

Cette commande permet d'afficher la version de Docker installée.

## 2.2 Vérification du fonctionnement de Docker

Nous avons exécuté la commande suivante :

```bash
docker run hello-world
```

Cette commande permet de télécharger et d'exécuter une image de test. Le message « Hello from Docker! » confirme que Docker fonctionne correctement.

## 2.3 Création du dépôt GitHub

Nous avons créé un dépôt GitHub nommé **NaturaShop** afin de sauvegarder le code source du projet et de faciliter le travail en groupe.

Le dépôt contient les fichiers de l'application, les Dockerfiles, le fichier Docker Compose et la documentation.

## 2.4 Résultats obtenus

L'environnement Docker a été installé et testé avec succès. Nous avons également créé le dépôt GitHub qui permet de partager et de versionner les fichiers du projet.

# PARTIE 3 : Développement d'une application Docker

## 3.1 Présentation de l'application

Dans cette partie, nous avons développé une application web simple avec le framework Flask de Python.

L'application s'appelle **NaturaShop** et représente une boutique de produits naturels. Elle permet d'afficher un message de bienvenue et de consulter une liste de produits.

## 3.2 Développement avec Flask

Nous avons utilisé Flask pour créer une API REST. L'application contient notamment les routes suivantes :

- `GET /` : affiche un message de bienvenue.
- `GET /products` : retourne la liste des produits disponibles.

Les données sont retournées au format JSON.

## 3.3 Création du Dockerfile

Nous avons créé un fichier nommé `Dockerfile` pour définir les instructions nécessaires à la construction de l'image Docker de l'application.

Ce fichier permet notamment de :

- choisir une image Python comme environnement de base ;
- définir le répertoire de travail ;
- installer les dépendances à partir de `requirements.txt` ;
- copier le code source ;
- démarrer l'application Flask.

## 3.4 Construction et exécution du conteneur

Nous avons construit l'image Docker avec la commande suivante :

```bash
docker build -t naturashop .
```

Ensuite, nous avons exécuté le conteneur :

```bash
docker run -p 8000:8000 naturashop
```

Cette commande permet d'accéder à l'application depuis le navigateur à l'adresse :

`http://localhost:8000`

## 3.5 Résultats obtenus

L'application Flask a été exécutée avec succès dans un conteneur Docker. Nous avons vérifié son fonctionnement en accédant à la page d'accueil et à la liste des produits.

Cette étape nous a permis de comprendre comment conteneuriser une application web avec Docker.

# CAPTURES D'ÉCRAN

## 1. État des conteneurs Docker

![Docker Containers](docs/docker-containers.png)

## 2. Service Catalogue

![Catalogue](docs/catalogue.png)

## 3. Service Commandes

![Commandes](docs/commandes.png)

## 4. Service Notifications

![Notifications](docs/notifications.png)

## 9. Conclusion

Ce mini-projet nous a permis de comprendre les principes de l'architecture microservices et de mettre en pratique les technologies Flask, Docker et Docker Compose.

Nous avons réussi à développer trois services indépendants, à assurer leur communication et à conserver les données grâce aux volumes Docker et à SQLite.

Ce projet représente une première expérience pratique dans le domaine du Cloud Computing et de la conteneurisation.
