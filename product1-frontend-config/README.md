# product1-frontend-config

Kubernetes manifests for **product1-frontend**, deployed by Argo CD.

- `frontend/` – Deployment, Service and PostSync smoke test (namespace
  `product1-frontend`). Argo CD syncs this folder.
- `argo/` – the Argo CD Application that points at
  `product1-frontend-config/frontend` in the `app-apps` repo.

To release a new version, change the image tag in `frontend/deployment.yaml`
and push. Argo CD syncs it automatically.
