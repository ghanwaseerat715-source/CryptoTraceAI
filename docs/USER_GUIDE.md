# User Guide
1. Start the API with `uvicorn backend.main:app --reload`.
2. Visit `/docs` to use all API endpoints.
3. Upload evidence using `POST /api/forensics/evidence`.
4. Copy the returned `stored_name` and call `GET /api/forensics/analyze/{stored_name}`.
5. Submit ciphertext to `POST /api/cryptanalysis/analyze`.
6. Use integrity baseline with absolute file paths that the server process is authorized to read.
7. Generate reports using `POST /api/reports/generate?format=json` (or html/csv/pdf).
8. Run tests with `python -m pytest -q`.

Do not upload evidence unless you have authority to examine it.
