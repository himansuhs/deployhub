How it works in our DeployHub project
1. A user logs in to DeployHub and requests a Deployment.
2. The request goes to our FastAPI backend.
3. The backend uses its ServiceAccount, deployhub-sa, to communicate with Kubernetes.
4. The RoleBinding connects deployhub-sa to the deployhub-deployer Role.
5. The Role grants permission to create Deployments in the deployhub-apps namespace.
6. Kubernetes allows the operation because the backend has the required permissions.
