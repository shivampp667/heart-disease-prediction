from http.server import BaseHTTPRequestHandler
import json, pathlib, math
FIELDS=['age','gender','height','weight','ap_hi','ap_lo','cholesterol','gluc','smoke','alco','active']
class handler(BaseHTTPRequestHandler):
 def do_POST(self):
  try:
   n=int(self.headers.get('Content-Length',0)); assert 0<n<10000
   d=json.loads(self.rfile.read(n)); values=[float(d[k]) for k in FIELDS]; assert all(math.isfinite(v) for v in values)
   out={'error':'Model unavailable: original cardio_train.csv and trained weights are required.'}; status=503
  except Exception: out={'error':'Invalid inputs'}; status=400
  self.send_response(status); self.send_header('Content-Type','application/json'); self.end_headers(); self.wfile.write(json.dumps(out).encode())
