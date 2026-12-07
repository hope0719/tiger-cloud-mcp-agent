import json, subprocess, time
p = subprocess.Popen(["tiger","mcp","start"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, bufsize=1)
def send(m): p.stdin.write(json.dumps(m)+"\n"); p.stdin.flush()
def recv():
    l=p.stdout.readline(); return json.loads(l) if l.strip() else None
send({"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"ghw-demo","version":"1.0"}}})
init=recv(); print("initialized:", init["result"]["serverInfo"]["name"], init["result"]["serverInfo"]["version"])
send({"jsonrpc":"2.0","method":"notifications/initialized","params":{}}); time.sleep(0.4)
send({"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}})
tools=recv()["result"]["tools"]; print("MCP tools:", len(tools), "->", ", ".join(t["name"] for t in tools[:8]), "...")
send({"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"db_query","arguments":{"service_id":"pqapmwanqg","query":"SELECT device_id, count(*) AS rows, round(avg(temperature)::numeric,2) AS avg_temp FROM metrics GROUP BY device_id ORDER BY device_id"}}})
r=recv()["result"]
print("db_query ->", r["structuredContent"]["execution_time"])
for row in r["structuredContent"]["result_sets"][0]["rows"]: print("   ", row)
p.terminate()
