# fix82: Render's default gunicorn timeout is 30s. When Render Postgres pauses
# or restarts, a request (admin page, booking) can take longer than 30s and
# gunicorn kills the worker -> 502/503 -> UptimeRobot alerts.
# These settings give slow queries time to finish instead of crashing.
# fix83: after the OOM (over 512MB) kills, keep concurrency lower and recycle
# the worker every 1000 requests so memory cannot creep up forever.
timeout = 120
graceful_timeout = 30
keepalive = 5
workers = 1
worker_class = "gthread"
threads = 2
max_requests = 1000
max_requests_jitter = 100
