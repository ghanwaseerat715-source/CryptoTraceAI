
import { useEffect, useState } from "react";
import {
  Shield, FileSearch, LockKeyhole, Activity,
  Bug, FileText, ScanSearch, Upload, RefreshCw,
  ArrowLeft, LoaderCircle
} from "lucide-react";

const API = "http://127.0.0.1:8000";

const modules = [
  { id: "forensics", name: "Digital Forensics", icon: FileSearch },
  { id: "crypto", name: "CipherMind AI", icon: LockKeyhole },
  { id: "integrity", name: "Integrity Monitor", icon: Activity },
  { id: "stego", name: "Steganography", icon: ScanSearch },
  { id: "bugs", name: "Bug Management", icon: Bug },
  { id: "reports", name: "Forensic Reports", icon: FileText }
];

export default function App() {
  const [health, setHealth] = useState("checking");
  const [page, setPage] = useState("home");
  const [busy, setBusy] = useState(false);
  const [result, setResult] = useState<any>(null);
  const [error, setError] = useState("");
  const [file, setFile] = useState<File | null>(null);
  const [text, setText] = useState("Wklv lv d whvw phvvdjh");
  const [shift, setShift] = useState("3");
  const [key, setKey] = useState("LEMON");
  const [decrypt, setDecrypt] = useState(false);
  const [path, setPath] = useState("");
  const [message, setMessage] = useState("Secret message");
  const [bugTitle, setBugTitle] = useState("");
  const [severity, setSeverity] = useState("Medium");
  const [description, setDescription] = useState("");
  const [bugs, setBugs] = useState<any[]>([]);
  const [bugStatus, setBugStatus] = useState("Open");
  const [caseId, setCaseId] = useState("CASE-001");
  const [investigationId, setInvestigationId] = useState("INV-001");
  const [evidenceId, setEvidenceId] = useState("EVIDENCE-001");
  const [notes, setNotes] = useState("");
  const [findings, setFindings] = useState('{"observation":"Enter verified findings"}');

  useEffect(() => {
    fetch(API + "/health")
      .then(r => {
        if (!r.ok) throw new Error();
        return r.json();
      })
      .then(() => setHealth("connected"))
      .catch(() => setHealth("offline"));
  }, []);

  async function request(url: string, options?: RequestInit) {
    const response = await fetch(API + url, options);
    if (!response.ok) {
      const body = await response.json().catch(() => null);
      throw new Error(body?.detail || body?.error || `HTTP ${response.status}`);
    }
    return response;
  }

  async function run(action: () => Promise<any>) {
    setBusy(true);
    setError("");
    setResult(null);
    try {
      const data = await action();
      setResult(data);
    } catch (e: any) {
      setError(e.message || "Request failed");
    } finally {
      setBusy(false);
    }
  }

  async function jsonRequest(url: string, body: any, method = "POST") {
    const r = await request(url, {
      method,
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body)
    });
    return r.json();
  }

  async function upload(url: string, field = "file", extra?: Record<string, string>) {
    if (!file) throw new Error("Please select a file first.");
    const form = new FormData();
    form.append(field, file);
    if (extra) {
      Object.entries(extra).forEach(([k, v]) => form.append(k, v));
    }
    const r = await request(url, { method: "POST", body: form });
    return r.json();
  }

  function download(blob: Blob, filename: string) {
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = filename;
    a.click();
    URL.revokeObjectURL(url);
  }

  async function generateReport(format: string) {
    if (!findings.trim()) throw new Error("Enter findings first.");
    let parsed;
    try {
      parsed = JSON.parse(findings);
    } catch {
      throw new Error("Findings must be valid JSON.");
    }
    const r = await request(`/api/reports/generate?format=${format}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        case_id: caseId,
        investigation_id: investigationId,
        evidence_id: evidenceId,
        findings: parsed,
        investigator_notes: notes
      })
    });

    if (format === "json") {
      const data = await r.json();
      setResult(data);
    } else {
      const blob = await r.blob();
      download(blob, `cryptotrace-report.${format}`);
      setResult({ message: `${format.toUpperCase()} report downloaded successfully.` });
    }
  }

  async function loadBugs() {
    const r = await request("/api/bugs");
    setBugs(await r.json());
  }

  useEffect(() => {
    if (page === "bugs") {
      loadBugs().catch(e => setError(e.message));
    }
  }, [page]);

  function openModule(id: string) {
    setPage(id);
    setResult(null);
    setError("");
    setFile(null);
  }

  function heading(title: string, subtitle: string) {
    return (
      <div className="module-heading">
        <button className="back" onClick={() => setPage("home")}>
          <ArrowLeft size={16} /> Dashboard
        </button>
        <h2>{title}</h2>
        <p>{subtitle}</p>
      </div>
    );
  }

  function filePicker(label = "Choose file") {
    return (
      <label className="file-picker">
        <Upload size={18} /> {file ? file.name : label}
        <input type="file" onChange={e => setFile(e.target.files?.[0] || null)} />
      </label>
    );
  }

  function actionButton(label: string, action: () => Promise<any>) {
    return (
      <button disabled={busy} onClick={() => run(action)}>
        {busy ? <LoaderCircle className="spin" size={16} /> : null}
        {busy ? "Processing..." : label}
      </button>
    );
  }

  return (
    <main>
      <header>
        <div className="brand">
          <Shield />
          <div>
            <h1>CryptoTrace AI</h1>
            <small>Decode Patterns. Detect Threats. Preserve Evidence.</small>
          </div>
        </div>
        <span className={health === "connected" ? "online" : "offline"}>
          API {health}
        </span>
      </header>

      {page === "home" && <>
        <section className="hero">
          <p>CYBER FORENSICS COMMAND CENTER</p>
          <h2>Investigate evidence. Analyze cryptographic patterns.</h2>
          <span>Digital forensics and cryptanalysis workspace</span>
        </section>

        <h2 className="section-title">Investigation Modules</h2>
        <section className="grid">
          {modules.map(m => {
            const Icon = m.icon;
            return (
              <button className="module-card" key={m.id} onClick={() => openModule(m.id)}>
                <Icon size={28} />
                <h3>{m.name}</h3>
                <p>Open module and perform analysis</p>
                <span>Open module →</span>
              </button>
            );
          })}
        </section>

        <section className="panel">
          <h2>Application self-check</h2>
          {actionButton("Run system checks", async () => {
            const r = await request("/api/tests/self-check", { method: "POST" });
            return r.json();
          })}
        </section>
      </>}

      {page === "forensics" && <>
        {heading("Digital Forensics", "Upload evidence, preserve a copy and inspect file properties.")}
        <section className="panel">
          <h3>Evidence intake</h3>
          {filePicker("Select evidence file")}
          {actionButton("Upload and preserve evidence", async () => {
            if (!file) throw new Error("Select an evidence file.");
            const form = new FormData();
            form.append("file", file);
            const r = await request("/api/forensics/evidence", { method: "POST", body: form });
            const intake = await r.json();
            const analysis = await request("/api/forensics/analyze/" + encodeURIComponent(intake.stored_name));
            return { intake, analysis: await analysis.json() };
          })}
        </section>
        <section className="panel">
          <h3>Encrypted file inspection</h3>
          {filePicker("Select file to inspect")}
          {actionButton("Inspect encryption indicators", async () => {
            if (!file) throw new Error("Select a file.");
            const form = new FormData();
            form.append("file", file);
            const r = await request("/api/encryption/inspect", { method: "POST", body: form });
            return r.json();
          })}
        </section>
      </>}

      {page === "crypto" && <>
        {heading("CipherMind AI", "Classical cipher operations and ciphertext analysis.")}
        <section className="panel">
          <label>Ciphertext or plaintext</label>
          <textarea value={text} onChange={e => setText(e.target.value)} />
          <div className="actions">
            {actionButton("Analyze text", async () => jsonRequest("/api/cryptanalysis/analyze", { text }))}
            {actionButton("Caesar encrypt/decrypt", async () => jsonRequest("/api/cryptanalysis/caesar", { text, shift: Number(shift) }))}
            {actionButton("Atbash", async () => jsonRequest("/api/cryptanalysis/atbash", { text }))}
          </div>
          <label>Caesar shift</label>
          <input value={shift} type="number" onChange={e => setShift(e.target.value)} />
        </section>
        <section className="panel">
          <h3>Vigenère cipher</h3>
          <label>Key</label>
          <input value={key} onChange={e => setKey(e.target.value)} />
          <label className="check-label">
            <input type="checkbox" checked={decrypt} onChange={e => setDecrypt(e.target.checked)} />
            Decrypt instead of encrypt
          </label>
          {actionButton("Run Vigenère", async () =>
            jsonRequest("/api/cryptanalysis/vigenere", { text, key, decrypt })
          )}
        </section>
      </>}

      {page === "integrity" && <>
        {heading("Integrity Monitor", "Create a SHA-256 baseline and detect subsequent file changes.")}
        <section className="panel">
          <label>Full file path on backend computer</label>
          <input value={path} onChange={e => setPath(e.target.value)}
            placeholder="C:\Evidence\sample.txt" />
          <p className="hint">The backend process must have permission to access this path.</p>
          {actionButton("Create integrity baseline", async () =>
            jsonRequest("/api/integrity/baseline", { files: [path] })
          )}
          {actionButton("Compare against baseline", async () => {
            const r = await request("/api/integrity/compare");
            return r.json();
          })}
        </section>
      </>}

      {page === "stego" && <>
        {heading("Steganography", "Inspect image LSB indicators, encode and decode messages.")}
        <section className="panel">
          <h3>Inspect image</h3>
          {filePicker("Choose image")}
          {actionButton("Inspect LSB statistics", async () => {
            if (!file) throw new Error("Select an image.");
            const form = new FormData();
            form.append("file", file);
            const r = await request("/api/steganography/inspect-image", { method: "POST", body: form });
            return r.json();
          })}
        </section>
        <section className="panel">
          <h3>Encode hidden message</h3>
          {filePicker("Choose PNG or supported image")}
          <label>Message</label>
          <textarea value={message} onChange={e => setMessage(e.target.value)} />
          {actionButton("Encode and download PNG", async () => {
            if (!file) throw new Error("Select an image.");
            const form = new FormData();
            form.append("file", file);
            form.append("message", message);
            const r = await request("/api/steganography/lab/encode", { method: "POST", body: form });
            download(await r.blob(), "stego.png");
            return { message: "Encoded PNG downloaded." };
          })}
        </section>
        <section className="panel">
          <h3>Decode hidden message</h3>
          {filePicker("Choose encoded PNG")}
          {actionButton("Decode message", async () => {
            if (!file) throw new Error("Select an image.");
            const form = new FormData();
            form.append("file", file);
            const r = await request("/api/steganography/lab/decode", { method: "POST", body: form });
            return r.json();
          })}
        </section>
      </>}

      {page === "bugs" && <>
        {heading("Bug Management", "Create issues and track their status.")}
        <section className="panel">
          <h3>Create bug</h3>
          <label>Title</label>
          <input value={bugTitle} onChange={e => setBugTitle(e.target.value)} />
          <label>Severity</label>
          <select value={severity} onChange={e => setSeverity(e.target.value)}>
            {["Critical", "High", "Medium", "Low", "Informational"].map(x =>
              <option key={x}>{x}</option>
            )}
          </select>
          <label>Description</label>
          <textarea value={description} onChange={e => setDescription(e.target.value)} />
          {actionButton("Create bug", async () => {
            const data = await jsonRequest("/api/bugs", {
              title: bugTitle, severity, description,
              reproduction_steps: "", status: "Open"
            });
            await loadBugs();
            return data;
          })}
        </section>
        <section className="panel">
          <div className="row-heading">
            <h3>Existing bugs</h3>
            <button onClick={() => run(loadBugs)}>Refresh</button>
          </div>
          {bugs.length === 0 ? <p>No bugs found.</p> : bugs.map(b => (
            <div className="bug-item" key={b.id}>
              <strong>#{b.id} — {b.title}</strong>
              <p>{b.severity} · {b.description}</p>
              <select value={b.status} onChange={async e => {
                const status = e.target.value;
                await run(async () => {
                  const r = await request(
                    `/api/bugs/${b.id}/status?status=${encodeURIComponent(status)}`,
                    { method: "PATCH" }
                  );
                  await loadBugs();
                  return r.json();
                });
              }}>
                {["Open", "In Progress", "Resolved", "Closed"].map(s =>
                  <option key={s}>{s}</option>
                )}
              </select>
            </div>
          ))}
        </section>
      </>}

      {page === "reports" && <>
        {heading("Forensic Reports", "Generate a report in JSON, HTML, CSV or PDF format.")}
        <section className="panel">
          <label>Case ID</label>
          <input value={caseId} onChange={e => setCaseId(e.target.value)} />
          <label>Investigation ID</label>
          <input value={investigationId} onChange={e => setInvestigationId(e.target.value)} />
          <label>Evidence ID</label>
          <input value={evidenceId} onChange={e => setEvidenceId(e.target.value)} />
          <label>Findings (valid JSON)</label>
          <textarea value={findings} onChange={e => setFindings(e.target.value)} />
          <label>Investigator notes</label>
          <textarea value={notes} onChange={e => setNotes(e.target.value)} />
          <div className="actions">
            {["json", "html", "csv", "pdf"].map(format =>
              <button key={format} disabled={busy}
                onClick={() => run(() => generateReport(format))}>
                Generate {format.toUpperCase()}
              </button>
            )}
          </div>
        </section>
      </>}

      {error && <section className="error">{error}</section>}
      {result !== null && <section className="panel result">
        <div className="row-heading">
          <h3>Operation result</h3>
          <button onClick={() => setResult(null)}>Clear</button>
        </div>
        <pre>{JSON.stringify(result, null, 2)}</pre>
      </section>}

      <footer>CryptoTrace AI · Local analysis API · Findings are indicators, not proof.</footer>
    </main>
  );
}
