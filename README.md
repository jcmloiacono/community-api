# Community API

## English

Community API is a legacy Django project developed by a team for the YouEtix ecosystem. It contains services for community membership, relationships, and reward points. Jean Carlo Martínez Lo Iacono led the project and collaborated in its development.

### Technologies

Python, Django, Django REST Framework, MySQL and Docker. The `main` branch also includes Swagger documentation via `drf-yasg`.

### Project status

This repository is a historical project prepared for review. Its dependencies date from 2023 and have not been updated or audited for current production use. It was designed to work with multiple existing MySQL databases and related services, including unmanaged tables. A complete database schema and seed data are not included. Running the application or its API therefore requires an appropriate independent test environment.

### Configuration

1. Create a Python virtual environment and install the dependencies listed in `requirements.txt`.
2. Copy `.env.example` to `.env`. Generate a unique `DJANGO_SECRET_KEY` and configure the database variables for your own environment. Keep `.env` private.
3. Use your own test databases and supporting services. Use test credentials and data only.
4. On `main`, the API routes are under `/api/v1/` and the Swagger interface is configured at `/swagger/`. Availability depends on a working environment and compatible databases.

The Docker and supervisor configurations are historical and have not been validated as a complete deployment setup. Do not use this code in production without updating dependencies, reviewing authentication and authorization, and testing the application.

## Italiano

Community API è un progetto Django storico sviluppato da un team per l'ecosistema YouEtix. Include servizi per l'appartenenza alle comunità, le relazioni e i punti premio. Jean Carlo Martínez Lo Iacono ha guidato il progetto e collaborato al suo sviluppo.

### Tecnologie

Python, Django, Django REST Framework, MySQL e Docker. Il branch `main` include anche la documentazione Swagger tramite `drf-yasg`.

### Stato del progetto

Questo repository contiene un progetto storico preparato per la consultazione. Le dipendenze risalgono al 2023 e non sono state aggiornate o verificate per l'uso attuale in produzione. Il sistema era progettato per utilizzare più database MySQL e servizi collegati, incluse tabelle non gestite da Django. Lo schema completo dei database e i dati iniziali non sono inclusi. Per eseguire l'applicazione e le API è quindi necessario un ambiente di test indipendente adeguato.

### Configurazione

1. Crea un ambiente virtuale Python e installa le dipendenze indicate in `requirements.txt`.
2. Copia `.env.example` in `.env`, genera una `DJANGO_SECRET_KEY` univoca e configura le variabili dei database per il tuo ambiente. Mantieni privato `.env`.
3. Usa database e servizi di test propri. Utilizza solo credenziali e dati di test.
4. Nel branch `main`, i percorsi API sono sotto `/api/v1/` e l'interfaccia Swagger è configurata su `/swagger/`. La disponibilità dipende da un ambiente funzionante e da database compatibili.

Le configurazioni Docker e supervisor sono storiche e non sono state validate come soluzione di distribuzione completa. Prima dell'uso in produzione occorre aggiornare le dipendenze, verificare autenticazione e autorizzazioni e testare l'applicazione.
