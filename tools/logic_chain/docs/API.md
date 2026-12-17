# FRAYMUS Local API v0.1

Runs on `http://127.0.0.1:8765`. All API responses are JSON. Optional `FRAYMUS_SERVER_TOKEN` protects API routes with `Authorization: Bearer <token>`; static dashboard is served without authentication.

## `GET /api/config`
Returns non-secret configured provider slots, passes, time budget and flag indicating permission to use remote providers. It strips `key_env` and does not expose API key values.

## `POST /api/run`

```json
{
  "request": "Create a dynamic simulated container",
  "approve_remote": false
}
```

Runs all sixteen stages **synchronously** and returns the full run JSON. This may take substantial time; v0.1 has no job queue or live progress stream. If config includes any cloud provider, both config's `allow_remote: true` and request's `approve_remote: true` are mandatory. Only one run may execute at a time (HTTP 409 otherwise). On a stage failure, the chain continues and records failure.

Example:

```bash
curl -s -X POST http://127.0.0.1:8765/api/run \
 -H 'Content-Type: application/json' \
 -d '{"request":"Define a deterministic simulation architecture"}'
```

## `GET /api/runs`
Returns the latest 100 saved run summaries.

## `GET /api/runs/{run_id}`
Returns a saved run. IDs are 16 lowercase hex characters. Contains original request, raw model responses and logged errors; handle as confidential data.

## `POST /api/export/{run_id}`
Writes `skills/candidate-{run_id}.json` and returns JSON. Its status is `candidate_unverified`. It is **not** executable software and no source code is generated or run.

## Errors
Bad request/schema HTTP 400, unauthorized 401, remote provider not approved 403, not found 404, running lock conflict 409, unhandled error 500. Individual provider failures are represented inside successful run results rather than HTTP error statuses.
