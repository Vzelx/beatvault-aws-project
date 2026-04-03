# 🎧 BeatVault — Cloud Music Streaming Platform

## 🚀 Overview

BeatVault is a cloud-based music streaming application built using AWS services. It allows users to upload, store, and stream music tracks while demonstrating a scalable, production-style cloud architecture.

---

## 🏗️ Architecture

User → Route 53 → Application Load Balancer → Auto Scaling Group (EC2)
→ S3 (music storage)
→ RDS MySQL (metadata)
→ ElastiCache Redis (sessions)

---

## ⚙️ Tech Stack

**Backend**

* Python (Flask)

**Frontend**

* HTML, Bootstrap, Jinja2

**AWS Services**

* EC2 (compute)
* S3 (object storage)
* RDS MySQL (database)
* ElastiCache Redis (session management)
* Application Load Balancer (traffic distribution)
* Auto Scaling Group (scalability)
* Route 53 (domain routing)

---

## ✨ Features

* User registration & login
* Upload music tracks to S3
* Stream tracks using presigned URLs
* Store track metadata in RDS
* Session management using Redis
* Scalable architecture with ALB + ASG
* Custom domain integration

---

## 📸 Demo

*(Add screenshots here)*

---

## 🛠️ Setup (Local)

```bash
git clone https://github.com/Vzelx/beatvault-aws-project.git
cd beatvault-aws-project

python -m venv venv
venv\Scripts\activate   # Windows

pip install -r requirements.txt
python app.py
```

---

## 🔐 Environment Variables

Create a `.env` file:

```
DB_HOST=
DB_USER=
DB_PASSWORD=
DB_NAME=beatvault

REDIS_HOST=
REDIS_PORT=6379

S3_BUCKET=
```

---

## ☁️ Deployment

The application was deployed on AWS using:

* Custom VPC with public/private subnets
* EC2 instances behind ALB
* Auto Scaling Group for high availability
* RDS and Redis in private subnets
* Route 53 for domain routing

---

## 📌 Notes

* Infrastructure was deployed and tested live on AWS
* Later decommissioned to reduce cost
* Fully reproducible using the provided code and architecture

---

## 📈 Future Improvements

* HTTPS (SSL via ACM)
* CI/CD pipeline (GitHub Actions)
* Monitoring with CloudWatch
* User-specific playlists

---

## 👤 Author

Vinit Chouhan
