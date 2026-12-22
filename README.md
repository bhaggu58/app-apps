# App1 – multi-repo Argo CD setup

| Folder | Git repo | Contains |
|---|---|---|
| `app1-frontend/` | (app code) | Flask UI that calls the backend |
| `app1-backend/` | (app code) | Flask JSON API |
| `app1-frontend-config/` | github.com/bhaggu58/app1-frontend-config | frontend manifests + Argo Application |
| `app1-backend-config/` | github.com/bhaggu58/appl-backend-config | backend manifests + Argo Application |
| `argocd-platform-config/` | github.com/bhaggu58/argocd-platform-config | AppProject `app1-project` |

## 1. Build and push the images

    docker build -t bhagvan58/app1-backend:v1.0.1  app1-backend
    docker build -t bhagvan58/app1-frontend:v1.0.0 app1-frontend
    docker push bhagvan58/app1-backend:v1.0.1
    docker push bhagvan58/app1-frontend:v1.0.0

(On an Apple Silicon Mac with an amd64 cluster, add `--platform linux/amd64`.)

## 2. Create the project, then the Applications

    kubectl apply -f argocd-platform-config/projects/app1-project.yaml
    kubectl apply -f app1-backend-config/argo/
    kubectl apply -f app1-frontend-config/argo/

## 3. Try it

    kubectl -n app1-frontend port-forward svc/app1-frontend-svc 8080:80
    open http://localhost:8080
echo # app-apps
