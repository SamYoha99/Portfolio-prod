Automated Multi-Tier Web Architecture on AWS
This project is a fully containerized, multi-tier web application deployed on an AWS EC2 instance and governed by a custom CI/CD pipeline. By bridging the gap between application development and scalable cloud deployment, this infrastructure is designed to support rapid iteration and reliable service delivery.

The Commercial & Operational Value
Understanding the technical backbone of digital products is critical for developing robust market entry strategies and commercial B2B frameworks. This automated architecture solves traditional capital and operational barriers by:

Eliminating Deployment Friction: Automated CI/CD pipelines remove manual server maintenance, drastically accelerating time-to-market for new features.

Ensuring Application Stability: Containerization guarantees that frontend updates do not disrupt or overwrite underlying backend database operations.

Optimizing Resource Allocation: Leveraging lightweight Docker images on cloud infrastructure maximizes efficiency and reduces ongoing operational costs.

Infrastructure & Tech Stack
The system is logically divided into three synchronized environments:

Frontend (Application): A Python Flask web server routing secure API endpoints.

Backend (Database): A persistent MySQL 8.0 instance utilizing mounted volumes to protect data integrity during system reboots or container rebuilds.

Orchestration & Automation: Docker Compose handles container management, while a Jenkins server listens for Git webhooks to execute zero-touch deployments upon every code push.

Hosting: Ubuntu Server on AWS EC2, secured via dedicated port management and inbound security groups.

Quick Start Guide
To run this infrastructure locally or on a fresh cloud instance, execute the following commands from your terminal:

Clone the repository:
git clone [https://github.com/SamYoha99/Portfolio-prod.git](https://github.com/SamYoha99/Portfolio-prod.git)

Navigate into the directory:
cd Portfolio-prod

Spin up the application and database:
docker compose up -d --build

Verify the deployment:
Open a browser and navigate to http://localhost:5000
.