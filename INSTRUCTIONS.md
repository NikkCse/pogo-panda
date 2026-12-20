# Pogo Panda 🐼

Hold to charge, release to jump. Land in the middle of a platform for a **PERFECT (+2)**.
Env variable: `MAX_POWER` (0.5–3.0, default 1.0). It sets jump strength.

## 1. Run locally
```bash
pip3 install -r requirements.txt
python3 app.py            # http://localhost:8080
python3 -m ruff check . && python3 -m pytest -q
```

## 2. Docker
```bash
docker build -t pogo-panda .
docker run -p 8080:8080 -e MAX_POWER=1.5 pogo-panda
```

## 3. Your turn (from memory)
ECR `pogo-panda` → task def `pogo-panda-task` (container `panda`, port 8080, ARM64)
→ cluster `pogo-cluster` → TG `pogo-tg` (IP, /health) → ALB `pogo-alb`
→ service `pogo-service` (**public subnets, Public IP ON**: no NAT needed, so it's cheaper)
→ CI/CD (same as Tower Stacker: new IAM role trust for the `pogo-panda` repo).

## Names to remember
| Thing | Name |
|---|---|
| ECR repo | pogo-panda |
| Task family | pogo-panda-task |
| Container | panda |
| Cluster / Service | pogo-cluster / pogo-service |
