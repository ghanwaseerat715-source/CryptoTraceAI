# CryptoTrace AI

### AI-Assisted Digital Forensics & Cryptanalysis Platform

**CryptoTrace AI** is a modular cybersecurity and digital forensics platform designed to assist with digital evidence analysis, classical cryptanalysis, file integrity verification, steganography inspection, encrypted file analysis, and forensic report generation.

The platform combines a **FastAPI backend** with a **React and TypeScript frontend**, providing an interactive workspace for cybersecurity students, researchers, and digital forensics enthusiasts.

---

## Project Overview

CryptoTrace AI provides a collection of forensic and cryptographic analysis tools in one platform.

Its objective is to simplify common digital investigation tasks through structured analysis, evidence handling, cryptographic operations, and report generation.

## Key Features

### 1. Digital Forensics
- Upload and preserve digital evidence copies.
- Generate SHA-256 and other supported file hashes.
- Analyze file metadata and file characteristics.
- Identify file types using file signatures.
- Inspect evidence through backend analysis endpoints.

### 2. CipherMind AI – Cryptanalysis
- Caesar cipher encryption and transformation.
- Atbash cipher operations.
- Vigenère cipher encryption and decryption.
- Ciphertext frequency analysis.
- Index of Coincidence (IC) analysis.
- Entropy analysis.
- Heuristic Caesar candidate ranking.

### 3. Integrity Monitor
- Create file integrity baselines.
- Generate SHA-256 checksums.
- Compare files against saved baselines.
- Identify modified or deleted files.

### 4. Steganography
- Inspect image LSB statistics.
- Encode hidden messages into images.
- Decode supported hidden messages.
- Generate downloadable PNG output.

### 5. Encrypted File Analyzer
- Inspect uploaded files.
- Calculate byte-level entropy.
- Identify supported file signatures.
- Inspect selected ZIP and PDF encryption indicators.

### 6. Bug Management
- Create and store bug records.
- Assign severity levels.
- View existing bugs.
- Update bug statuses.

### 7. Forensic Reports
- Generate forensic investigation reports.
- Export reports in JSON, HTML, CSV, and PDF formats.
- Include investigation identifiers and findings.
- Generate a SHA-256 report integrity digest.

### 8. Application Self-Check
- SHA-256 hashing test.
- PNG signature recognition test.
- Caesar cipher transformation test.
- Vigenère cipher transformation test.

---

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React |
| Programming Language | TypeScript |
| Build Tool | Vite |
| Styling | CSS |
| Icons | Lucide React |
| Backend | Python |
| API Framework | FastAPI |
| Data Validation | Pydantic |
| Database | SQLite |
| ORM | SQLAlchemy |
| Image Processing | Pillow |
| Testing | Pytest |
| Cryptographic Hashing | SHA-256 |

---

## Project Structure

```text
CryptoTraceAI/
│
├── backend/
│   ├── core/
│   ├── models/
│   ├── routers/
│   ├── services/
│   └── main.py
│
├── frontend/
│   ├── src/
│   │   ├── App.tsx
│   │   ├── main.tsx
│   │   ├── style.css
│   │   └── vite-env.d.ts
│   ├── index.html
│   ├── package.json
│   └── vite.config.ts
│
├── tests/
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation and Setup

### Prerequisites

Install the following:

- Python 3.12
- Node.js and npm
- Git
- Visual Studio Code (recommended)

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/CryptoTraceAI.git
cd CryptoTraceAI
```

### 2. Backend Setup

Create a virtual environment:

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install backend dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Start the backend:

```powershell
python -m uvicorn backend.main:app --reload
```

Backend URL:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

### 3. Frontend Setup

Open a second terminal:

```powershell
cd frontend
npm.cmd install
```

Start the frontend:

```powershell
npm.cmd run dev
```

Frontend URL:

`http://localhost:5173`

### 4. Production Build

Run:

```powershell
npm.cmd run build
```

The production build is generated inside:

```text
frontend/dist/
```

---

## API Modules

The backend exposes REST API endpoints for the following modules:

| Module | Main API Prefix |
|---|---|
| Digital Forensics | `/api/forensics` |
| Cryptanalysis | `/api/cryptanalysis` |
| Encrypted File Analysis | `/api/encryption` |
| Integrity Monitoring | `/api/integrity` |
| Steganography | `/api/steganography` |
| Anomaly Detection | `/api/anomaly` |
| Bug Management | `/api/bugs` |
| Case Management | `/api/cases` |
| Forensic Reports | `/api/reports` |
| Self-Check | `/api/tests` |

Full endpoint details are available through FastAPI Swagger documentation at `/docs`.

---

## Testing

Backend tests can be executed using:

```powershell
python -m pytest -q
```

The frontend production build can be verified using:

```powershell
cd frontend
npm.cmd run build
```

The initial project verification included:

- 4 passing backend tests.
- Successful TypeScript compilation.
- Successful Vite production build.

These checks represent initial project verification, not comprehensive security validation.

---

## Important Technical Limitations

CryptoTrace AI is an educational and research-oriented project. It should not be considered a production-ready forensic investigation suite.

- Authentication and role-based access control are not implemented.
- A complete forensic chain-of-custody workflow is not implemented.
- Integrity monitoring currently uses saved baselines and manual comparison rather than continuous real-time monitoring.
- Anomaly detection uses transparent rule-based heuristics, not a trained machine learning model.
- CipherMind currently implements selected classical ciphers rather than every known cryptographic algorithm.
- High entropy is an indicator and does not independently prove encryption.
- Steganography statistics cannot independently prove the presence or absence of hidden data.
- Evidence storage and report handling require additional hardening before professional forensic deployment.

---

## Security and Responsible Use

This project is intended for:

- Cybersecurity education.
- Digital forensics learning.
- Cryptography research.
- Authorized file analysis.
- Academic and laboratory experimentation.

Only analyze files and digital evidence that you own or have explicit authorization to examine.

Do not use this project as the sole basis for legal, forensic, or security conclusions.

---

## Future Improvements

Potential development areas include:

- Authentication and authorization.
- Advanced case and evidence management.
- Stronger chain-of-custody records.
- Additional classical and modern cryptographic analysis tools.
- Advanced anomaly detection.
- Automated forensic report enhancements.
- Expanded unit and integration testing.
- Real-time integrity monitoring.

---

## Author

**Ghanwa Seerat**

Cybersecurity | Digital Forensics | Cryptography | Software Development

---

## License

This project is currently available for educational and research purposes. Add an explicit open-source license before allowing others to reuse, modify, or distribute it.