# Manufacturing Asset & Change Manager (MACM)

**Status: In development.** A manufacturing-first portfolio project for tracking equipment, optional OT network records, and the engineering changes that affect them.

MACM brings together industrial networking, OT cybersecurity, Python/Flask development, and engineering governance. It keeps the proposed work separate from the installed asset record. It does not connect to, configure, or monitor equipment.

## What works today

- Maintain an asset register with controlled manufacturing cells, location filtering, and role-based access. Authorised users can add assets; direct edits to asset details are limited to planned equipment and the appropriate engineering roles.
- Record optional OT addressing, VLAN, Purdue level, security zone, and connection purpose. The app checks IPv4 and subnet inputs and rejects duplicate IPs. Engineers can view recorded network details without editing them.
- Create engineering change requests (ECRs), link affected assets from Inventory, and show those links on the request. Filter **My change requests** by affected asset and current cell.
- Use the inherited ECR review queue, approval and status workflow, evidence attachments, audit history, and reports.

## First demo: fictional EMA-100 actuator line

The goal is to commission assembly, end-of-line test, and packing, with OT network details recorded only for the test station to support result traceability. The demo will follow one equipment change from proposal through approval, implementation, and verification, then record the outcome of a simulated pilot batch.

The asset register and ECR links are in place. Commissioning evidence, the verified update of the installed record, and the pilot-batch workflow are still to be built. The project stays **In development** until the full demo works end to end. Start the app and open **Project roadmap** for the detailed milestones.

## Run locally

Use Python 3.12 and run these commands from the repository root on Linux or macOS:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export SECRET_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
python -m flask --app run.py db upgrade
python -m flask --app run.py run
```

Open [MACM locally](http://127.0.0.1:5000/). Leave `DATABASE_URL` unset to use the local SQLite database. The migrations create an empty database; the repository does not provide pre-seeded accounts, cells, assets, or ECRs. **Create account** registers an Engineer. Admin and governance workflows require a separately provisioned local test role.

Use fictional records and evidence only. This setup is for local development, not an internet-facing or production deployment. Do not commit databases, environment secrets, or evidence uploads.

## Original prototypes

- [Engineering Change Request Platform](https://github.com/jablonsky/Engineering-Change-Request-Platform) — approval workflow, evidence, and reporting foundation.
- [OT Inventory](https://github.com/jablonsky/OT-Inventory) — asset and optional OT network record patterns.

MACM is a separate project. The original repositories remain intact.
