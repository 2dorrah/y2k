#!/usr/bin/env python3
"""Local-only Y2K cyberpunk simulation dashboard.

Run: python y2k_local_sim.py
Open: http://127.0.0.1:8000
This is a visual/status simulator only. It does not create, execute, or spread malware,
scan networks, access external systems, or perform cryptocurrency mining.
"""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from datetime import datetime, timezone

HOST = "127.0.0.1"
PORT = 8000

PAGE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Y2K Singularity — Local Simulation</title>
<style>
:root{color-scheme:dark;--cyan:#00d9ff;--blue:#168bff;--violet:#bd55ff;--green:#4dff72;--gold:#ffd45c}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(circle at 50% 15%,#102e59,#030611 60%);color:#eafaff;font:15px system-ui,Segoe UI,sans-serif}
header{padding:22px 18px;text-align:center;border-bottom:1px solid var(--cyan);box-shadow:0 0 22px #008dff55}
h1{margin:0;color:var(--gold);letter-spacing:.08em;text-shadow:0 0 12px #ff9b00}header p{margin:7px 0 0;color:#9feaff}
main{max-width:1050px;margin:22px auto;padding:0 16px}.banner{border:1px solid var(--green);box-shadow:0 0 18px #00ff6650;border-radius:12px;padding:14px;text-align:center;color:var(--green);font-weight:800;letter-spacing:.08em}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(235px,1fr));gap:14px;margin-top:16px}
.card{background:#071326dd;border:1px solid #078edc;border-radius:12px;padding:16px;box-shadow:inset 0 0 18px #0066aa22,0 0 12px #007bff22}
h2{font-size:15px;color:var(--cyan);margin:0 0 12px;text-transform:uppercase;letter-spacing:.05em}
.metric{font-size:27px;color:var(--green);font-weight:800}.muted{color:#9bb8ce}.bar{height:8px;background:#142b43;border-radius:8px;overflow:hidden;margin:9px 0}.bar span{display:block;height:100%;width:100%;background:linear-gradient(90deg,var(--blue),var(--violet),var(--green))}
ul{padding-left:19px;margin:8px 0}li{margin:6px 0}.ok{color:var(--green)}.warn{color:var(--gold)}
button{border:1px solid var(--cyan);border-radius:8px;padding:10px 14px;background:#062644;color:#eaffff;font-weight:700;cursor:pointer}button:hover{background:#0b4770}
.actions{display:flex;gap:10px;flex-wrap:wrap;margin-top:12px}.log{font:13px ui-monospace,monospace;color:#9ce8ff;white-space:pre-wrap;line-height:1.65}
footer{text-align:center;color:#7899b1;padding:24px 10px;font-size:12px}
</style>
</head>
<body>
<header><h1>Y2K SINGULARITY // LOCAL SIMULATION</h1><p>V15.0 concept dashboard · loopback only</p></header>
<main>
<div class="banner" id="state">● SIMULATION READY — NO NETWORK ACTIONS</div>
<div class="grid">
<section class="card"><h2>Simulation status</h2><div class="metric" id="status">STANDBY</div><div class="bar"><span id="progress" style="width:0%"></span></div><div class="muted" id="updated">Waiting for local activation</div><div class="actions"><button onclick="activate()">Start simulation</button><button onclick="resetSim()">Reset</button></div></section>
<section class="card"><h2>Concept modules</h2><ul><li class="ok">Neon HUD interface</li><li class="ok">Y2K date-rollover model</li><li class="ok">Event/log visualizer</li><li class="ok">Defensive checklist</li><li class="warn">No executable virus payload</li></ul></section>
<section class="card"><h2>Safety controls</h2><ul><li>Bound to 127.0.0.1 only</li><li>No outbound network requests</li><li>No file modification or persistence</li><li>No credential capture or exploitation</li><li>Manual stop/reset controls</li></ul></section>
<section class="card"><h2>Defensive readiness</h2><div class="metric">PROTECTED</div><div class="bar"><span></span></div><ul><li>Patch date-handling software</li><li>Back up important data</li><li>Review logs and alerts</li><li>Isolate suspicious files safely</li></ul></section>
<section class="card"><h2>Simulation event log</h2><div class="log" id="log">[LOCAL] Dashboard loaded.\n[LOCAL] Waiting for operator input.</div></section>
<section class="card"><h2>Y2K date test</h2><p class="muted">A harmless date rollover demonstration.</p><div class="metric">1999 → 2000</div><p class="muted">Checks display logic only; it does not touch system dates.</p><button onclick="dateTest()">Run date rollover demo</button></section>
</div>
</main>
<footer>LOCAL VISUAL SIMULATOR ONLY · Not malware · Not a mining client · No real deployment to external systems</footer>
<script>
const logEl=document.getElementById('log');
function add(s){logEl.textContent+='\\n['+new Date().toLocaleTimeString()+'] '+s}
function activate(){document.getElementById('status').textContent='RUNNING';document.getElementById('state').textContent='● SIMULATION ACTIVE — LOCAL VISUAL MODE';document.getElementById('progress').style.width='100%';document.getElementById('updated').textContent='Started '+new Date().toLocaleString();add('Simulation started; no network or system actions performed.')}
function resetSim(){document.getElementById('status').textContent='STANDBY';document.getElementById('state').textContent='● SIMULATION READY — NO NETWORK ACTIONS';document.getElementById('progress').style.width='0%';document.getElementById('updated').textContent='Reset '+new Date().toLocaleString();logEl.textContent='[LOCAL] Simulation reset.\\n[LOCAL] Waiting for operator input.'}
function dateTest(){add('Date rollover demo: 1999-12-31 → 2000-01-01 (illustrative only).')}
</script>
</body></html>"""

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/status":
            payload = {"mode": "local_visual_simulation", "active": True,
                       "network_actions": False, "timestamp": datetime.now(timezone.utc).isoformat()}
            body = json.dumps(payload).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if self.path not in ("/", "/index.html"):
            self.send_error(404)
            return
        body = PAGE.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args))

if __name__ == "__main__":
    print(f"Y2K local simulation running at http://{HOST}:{PORT}")
    print("Press Ctrl+C to stop. This server is loopback-only.")
    try:
        ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt:
        print("\nSimulation server stopped.")
