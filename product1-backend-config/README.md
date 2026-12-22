# product1-backend-config

Helm chart for **product1-backend**, deployed by Argo CD.

- `backend/` – Helm chart (`Chart.yaml`, `values.yaml`, `templates/`) for the
  Namespace, ResourceQuota, PreSync migration Job, Deployment and Service
  (namespace `product1-backend`). Argo CD renders and syncs this chart.
- `argo/` – the Argo CD Application that points at
  `product1-backend-config/backend` in the `app-apps` repo as a Helm source.

To release a new version, change `image.tag` (and `env.APP_VERSION`) in
`backend/values.yaml` and push. Argo CD syncs it automatically.

Render locally:

```sh
helm lint backend
helm template product1-backend backend
```
