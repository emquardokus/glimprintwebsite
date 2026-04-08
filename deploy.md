# Deployment Guide: GLIMPRINT on DigitalOcean

This guide covers the steps to deploy the GLIMPRINT systemic alliance website to a DigitalOcean Droplet with automatic SSL via Traefik.

## Prerequisites

1.  A **DigitalOcean Droplet** (Ubuntu 22.04 or 24.04 recommended).
2.  A **Domain Name** (`glimprint.org`) with DNS records pointing to your Droplet's IP address:
    *   `A` record for `glimprint.org` -> `[DROPLET_IP]`
    *   `A` record for `www.glimprint.org` -> `[DROPLET_IP]`

---

## Step 1: Server Setup

SSH into your Droplet and install Docker:

```bash
# Update and install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Install Docker Compose (if not already present)
sudo apt-get install docker-compose-v2
```

---

## Step 2: Prepare the Application Directory

1.  Clone the repository on the Droplet:
    ```bash
    git clone https://github.com/your-username/glimprint.git
    cd glimprint
    ```

2.  **Create the production environment file**:
    Create a file named `.env.prod` and add your production secrets:
    ```bash
    nano .env.prod
    ```
    Add the following content (and replace with real secrets):
    ```ini
    SECRET_KEY=a_very_long_random_string_here
    # Mailing configuration (optional but recommended)
    SMTP_SERVER=smtp.gmail.com
    SMTP_PORT=587
    SMTP_USER=admin@glimprint.org
    SMTP_PASSWORD=your-app-password
    ```

3.  **Ensure the database directory exists**:
    ```bash
    mkdir -p db
    # If you have a local db you want to migrate, upload it to db/glimprint.db
    # Otherwise, the app will create a fresh one on first run.
    ```

---

## Step 3: Launch with Docker Compose

Run the following command to build the image and start the services in the background:

```bash
sudo docker compose up -d --build
```

---

## Step 4: Verification

1.  **Check logs**:
    ```bash
    sudo docker compose logs -f
    ```
    *Look for any errors during the Traefik SSL certificate acquisition.*

2.  **Visit the site**:
    Go to `https://glimprint.org` in your browser. It should have a valid SSL certificate.

3.  **Admin Login**:
    Access the admin dashboard at `https://glimprint.org/admin/login`.
    *Note: If you are using a fresh database, you will need to create an admin user inside the container:*
    ```bash
    sudo docker compose exec app python scripts/create_admin.py admin <password> admin@glimprint.org
    ```

---

## Maintenance

*   **View Logs**: `sudo docker compose logs -f app`
*   **Stop the site**: `sudo docker compose down`
*   **Update the site**:
    ```bash
    git pull
    sudo docker compose up -d --build
    ```
