# Smart Traffic Control System with AI and Sensors

![Project Date](https://img.shields.io/badge/Date-20%20%2F%2005%20%2F%202026-brightgreen)
![Course](https://img.shields.io/badge/Course-COMP102--Software%20Development%20Processes-blue)

[cite_start]This repository contains the comprehensive system architecture, data models, and functional simulation scripts developed for the COMP102 Term Project[cite: 1]. [cite_start]The project strictly follows a sequential, structured **Waterfall Development Methodology**[cite: 15, 20].

---

## 👥 Project Team & Roles

- [cite_start]**Kaan Tansuker** - System Architect (SDLC Management, Architecture Design, Test QA) [cite: 2]
- [cite_start]**Ali Ersel Yurtsal** - AI & Backend Specialist (AI Models, Database, API Core) [cite: 2]
- [cite_start]**Ege Oral** - IoT & Hardware Specialist (Sensor Integration, DFD, Edge Infrastructure) [cite: 2]
- [cite_start]**Münür Kaderlioğlu** - UI & Frontend Specialist (Mobile App, Municipality Dashboard, UX) [cite: 3]

---

## 📂 Project Architecture Layout

- [cite_start]`docs/`: System architectural diagrams, Use Cases, and full specification reports[cite: 4, 22].
- [cite_start]`src/backend/`: Python Flask API and core Deep Learning modules (LSTM/CNN)[cite: 22, 30].
- [cite_start]`src/frontend/`: Interactive Web Dashboard and Driver UI layout prototypes[cite: 22, 30].
- [cite_start]`scripts/`: Data pipeline and vehicular traffic simulation utilities[cite: 22].
- [cite_start]`tests/`: End-to-end integration, security, and system testing scenarios[cite: 22, 38].

---

## [cite_start]⚙️ 4-Layer System Architecture [cite: 21]

1. [cite_start]**Data Source Layer:** Vehicle GPS probe data, Driver Mobile App coordinates, Traffic Cameras, IoT Sensors, and Weather APIs[cite: 22].
2. [cite_start]**Edge Processing Layer:** Roadside unit microservices performing preliminary analysis, local accident filtering, and data compression[cite: 22].
3. [cite_start]**Central System (AI Core):** Deep AI analysis, model training, intensity estimation, traffic prediction, and complex incident handling[cite: 22].
4. [cite_start]**Application & Feedback Layer:** Driver mobile notifications, municipality management dashboard, emergency service guidance, and reporting[cite: 22].

---

## [cite_start]🧪 Comprehensive Test Cases [cite: 40]

- [cite_start]**TC1 (Unit Test):** Sensor to Central Processing System accurate data transfer validation[cite: 40].
- [cite_start]**TC5 (System Test):** Emergency C-V2X signal broadcast overrides standard signal cycle to deploy priority green wave corridor within < 2 seconds[cite: 40].
- [cite_start]**TC6 (Reliability Test):** Automated fallback mechanics triggered upon simulation of absolute hardware sensor failure[cite: 40].
