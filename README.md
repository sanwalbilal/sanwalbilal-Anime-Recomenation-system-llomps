# AniFind

A Streamlit-based anime recommender app powered by a vector search and AniList enrichment.

## Setup

1. Build the Docker image:
   ```bash
   docker build -t anifind:latest .
   ```

2. Run locally:
   ```bash
   docker run --rm -p 8501:8501 anifind:latest
   ```

3. Access the app at `http://localhost:8501`.

## Kubernetes

Apply the deployment and service manifest:

```bash
kubectl apply -f k8s-deployment.yaml
```

Then check service status:

```bash
kubectl get svc anifind-service
```
```
