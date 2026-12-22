# app-apps

Source code and Argo CD deployment config for product1.

| Folder | Contents |
| --- | --- |
| `product1-backend/` | Backend Flask app and Dockerfile |
| `product1-frontend/` | Frontend Flask app and Dockerfile |
| `product1-backend-config/` | Helm chart and Argo CD Application for the backend |
| `product1-frontend-config/` | Manifests and Argo CD Application for the frontend |

Register the apps with Argo CD:

```sh
kubectl apply -f product1-backend-config/argo/
kubectl apply -f product1-frontend-config/argo/
```
