
# 🔐 Federated Learning–Based Biometric Authentication

A complete **federated learning system** for biometric authentication where **biometric data never leaves the client device**.
Each client maintains its **own biometric data and local model**, while a central server coordinates **federated learning rounds** to build a **shared global model**.

This project demonstrates:

* Privacy-preserving machine learning
* Federated averaging (FedAvg)
* Secure local authentication
* Model integrity and tampering detection

---

## 🎯 Project Objectives

* Train biometric authentication models **locally on user devices**
* Prevent sharing of **raw biometric data**
* Aggregate learning using **federated learning**
* Provide **verifiable proof** of global model updates
* Detect **local model tampering**
* Demonstrate **realistic authentication behavior**

---

## 🧠 Core Concepts Used

* Federated Learning (FedAvg)
* Biometric Authentication
* Privacy-Preserving ML
* Distributed Training
* Model Integrity Verification
* Secure Local Inference

---

## 🏗️ System Architecture

```
+-------------+        model weights        +----------------+
|   Client 1  |  ------------------------> |                |
| (Local ML)  |                             |                |
+-------------+                             |                |
                                            | Federated      |
+-------------+        model weights        | Server         |
|   Client 2  |  ------------------------> | (Global Model) |
| (Local ML)  |                             |                |
+-------------+                             |                |
                                            +----------------+

Authentication happens ONLY on client side
```

---

## 🚀 Key Features

* ✅ Multiple isolated clients
* ✅ Separate local storage per client
* ✅ Local biometric enrollment
* ✅ Deterministic authentication (stable results)
* ✅ Manual federated learning rounds
* ✅ Global model hash verification
* ✅ Layer-wise weight change inspection
* ✅ Local model tampering detection
* ✅ No biometric data sent to server

---

## 📁 Project Structure

```
federated-biometric-auth/
│
├── shared/
│   ├── __init__.py
│   ├── model.py              # Neural network architecture
│   └── inspect.py            # Weight inspection utilities
│
├── server/
│   ├── __init__.py
│   ├── server.py             # Flask server
│   ├── aggregator.py         # Federated averaging logic
│   ├── global_model.py       # Global model storage & hashing
│   ├── utils.py              # Weight diff summarization
│   └── storage/
│       └── global_model.pt   # Stored global model
│
├── client/
│   ├── __init__.py
│   ├── client.py             # Client CLI
│   ├── biometric.py          # Biometric enrollment & loading
│   ├── local_model.py        # Local model storage & hashing
│   ├── tamper_model.py       # Local model tampering simulation
│   └── storage/
│       ├── client1/
│       ├── client2/
│       └── client3/
│
├── requirements.txt
└── README.md
```

---

## 🛠️ Setup Instructions

### 1️⃣ Create Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / Mac**

```bash
source .venv/bin/activate
```

---

### 2️⃣ Install Dependencies

``
pip install flask torch numpy requests
``

## ▶️ Running the Project

### 🔹 Step 1: Start the Server

From project root:
open one terminal
```bash
python -m server.server
```

Expected output:

```
Running on http://127.0.0.1:5000
```

---

### 🔹 Step 2: Verify Server Is Running

```bash
http://127.0.0.1:5000/global
```

Expected:

* JSON response
* Global model hash
* Model weights

---

## 👤 Running Clients

### 🔹 Step 3: Start Multiple Clients

Open **two or more terminals**:

open atleat two terminals

```bash
python -m client.client
```

When prompted, enter unique IDs:

```
client1
client2
```

Each client has:

* Separate biometric data
* Separate local model
* Separate storage directory

---

## 🧑‍💻 Client Menu

```
1. Enroll Biometric
2. Authenticate
3. Send Local Update
4. Receive Global Model
5. Exit
```

---

do the below process for all clients with minimal time gap 
### ✅ 1. Enroll Biometric

```
1
```

What happens:

* Biometric template saved locally
* Local model trained
* Hash printed (before & after)

---

### ✅ 2. Authenticate (Local Only)

```
2
```

Example output:

```
Authentication confidence: 0.92
AUTH RESULT: AUTHORIZED
```

✔ No server call
✔ Uses only local model

---

### ✅ 3. Send Local Update

now send the local update to server for all clients 
by clicking 3
```
3
```

What happens:

* Local model weights sent to server
* No biometric data is transmitted

Server log:

```
Received update from client1
```

---

## 🌍 Federated Learning

### 🔹 Step 4: Trigger Federated Round

Run from **any terminal**:
or can also run  on postman with POST request

```bash
curl -X POST http://127.0.0.1:5000/federated-round
```

---

### ✅ Example Response

```json
{
  "status": "success",
  "participants": ["client1", "client2"],
  "global_model": {
    "hash_before": "abc123...",
    "hash_after": "def456..."
  },
  "weight_changes": {
    "net.0.weight": {
      "mean_before": -0.0023,
      "mean_after": -0.0019,
      "mean_abs_diff": 0.0048,
      "max_abs_diff": 0.0213
    }
  }
}
```

✔ Proof of aggregation
✔ Proof of learning
✔ Verifiable numeric change

---

### 🔹 Step 5: Clients Receive Global Model

now update the clients local model

In **each client**:

```
4
```

Output:

```
Local hash BEFORE global: xxxx
Local hash AFTER global: yyyy
```

---

## 🔐 Model Tampering Test (Authenticity Validation)

### 🔹 Step 6: Tamper Local Model
open another terminal and run this script

```bash
python -m client.tamper_model
```

Enter:
here enter client ID:
for example:
```
client2
```

Output:

```
Model tampered successfully
```

---

### 🔹 Step 7: Authenticate Again

In `client2` terminal:

```
2
```

Expected:

```
Authentication confidence: 0.23
AUTH RESULT: UNAUTHORIZED
```

✔ Tampering detected
✔ Other clients unaffected

---

## 🧪 Verification Checklist

| Test                           | Result |
| ------------------------------ | ------ |
| Server `/global` reachable     | ✅      |
| Clients isolated               | ✅      |
| Deterministic auth             | ✅      |
| ≥2 clients change global model | ✅      |
| Weight diffs visible           | ✅      |
| Tampering causes failure       | ✅      |
| No biometric data on server    | ✅      |

---

## 🔐 Privacy & Security Guarantees

* ❌ No biometric data leaves client
* ❌ No centralized biometric database
* ✅ Only model weights shared
* ✅ Authentication fully local
* ✅ Tampering invalidates trust

---

## 🎓 One-Line Project Explanation

> This project implements a federated learning-based biometric authentication system where local models are trained on user devices and only model updates are aggregated on the server, ensuring privacy, security, and verifiable learning.

---

## 🚀 Future Enhancements

* Differential Privacy
* Secure Aggregation
* Accuracy tracking graphs
* Malicious client detection
* Web-based dashboard
* Blockchain audit logs

---

## 📜 License

This project is intended for **educational and research purposes**.

---

```
🙌 Author
Vishnu Vardhan
B.Tech Student | AI & Full Stack Developer |
```
