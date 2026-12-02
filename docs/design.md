# ShipSafe: design

## What it is
An uptime monitoring service, built and run like a real production system.
It is a learning project: Rani types the code, Claude explains and reviews.

## App
- API (Python, FastAPI): add, list and delete monitors; status and history
- Scheduler: puts due checks on a Redis queue
- Worker: runs checks and saves results to PostgreSQL
- Down after 3 failures in a row; up again on recovery
- `/health`, `/ready`, `/metrics`
- Block URLs that resolve to internal addresses (SSRF)
- Out of scope for v1: accounts, payments, frontend, email alerts

## Flow
Pull request -> Jenkins (lint, tests, scans) -> merge -> image build, scan, push
-> tag updated in `shipsafe-config` -> ArgoCD deploys dev -> smoke test
-> approval -> same image to prod -> Prometheus/Grafana watch -> rollback by revert

## Phases
| # | Phase | Done when |
|---|-------|-----------|
| 1 | App, tests, Docker, Compose | One command runs everything and a URL gets checked |
| 2 | Local VM, Terraform, Ansible | VM destroyed and rebuilt by script |
| 3 | Jenkins pipeline and shared library | A bad commit is blocked |
| 4 | Kubernetes (kind), Helm, autoscaling | A killed pod recovers |
| 5 | ArgoCD, dev and prod, rollback | A merge reaches dev with no manual commands |
| 6 | Metrics, dashboards, logs, alerts, SLOs | A failure raises an alert |
| 7 | Secrets, network policies, signing, restore drills | Restore works; 3 incident reports |
| 8 | AWS with Terraform (EKS), demo, destroy | Demo recorded; nothing left running |

Phases 1-7 are free and local. Phase 8 costs money: set a budget alert first,
check current prices, and never expose the demo to the whole internet.
