# 🎧 BeatVault — Cloud Music Streaming Platform

## 🚀 Overview

BeatVault is a cloud-based music streaming application built using AWS services. It allows users to upload, store, and stream music tracks while demonstrating a scalable, production-style cloud architecture.

---

## 🏗️ Architecture Overview

The application follows a multi-tier, scalable AWS architecture:

1. **User Request Flow**

   * Users access the application via a custom domain configured using Route 53
   * Traffic is routed to an Application Load Balancer (ALB)

2. **Load Balancing & Compute Layer**

   * ALB distributes incoming HTTP requests across EC2 instances
   * EC2 instances are managed by an Auto Scaling Group (ASG) for high availability and fault tolerance

3. **Application Layer (Flask)**

   * Flask handles user authentication, file uploads, and request routing
   * Sessions are managed using Redis (ElastiCache)

4. **Storage Layer**

   * **Amazon S3** stores uploaded music files
   * Files are accessed using presigned URLs for efficient streaming

5. **Database Layer**

   * **Amazon RDS (MySQL)** stores:

     * User accounts
     * Track metadata (name, artist, file key)

6. **Caching Layer**

   * **ElastiCache (Redis)** stores user session data
   * Enables stateless EC2 instances and supports scaling

7. **Network & Security**

   * Custom VPC with public and private subnets
   * EC2 instances in public subnets
   * RDS and Redis deployed in private subnets
   * Security groups restrict access between services

---

## 🔄 Request Flow (Step-by-Step)

1. User sends request to `beatvault.space`
2. Route 53 resolves domain to ALB
3. ALB forwards request to a healthy EC2 instance
4. Flask application processes the request:

   * Upload → stored in S3
   * Metadata → stored in RDS
   * Session → stored in Redis
5. For playback, a presigned S3 URL is generated
6. User streams music directly from S3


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
