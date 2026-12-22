from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from kubernetes import client, config
from kubernetes.client.exceptions import ApiException
from typing import Annotated
import re

router = APIRouter(prefix="/kubernetes", tags=["Kubernetes"])

NAMESPACE = "deployhub-apps"


class DeploymentRequest(BaseModel):
    name: str
    image: str
    replicas: Annotated[int, Field(ge=1, le=5)] = 1


@router.post("/deploy", status_code=201)
def create_deployment(request: DeploymentRequest):

    # Validate the Kubernetes Deployment name
    if not re.fullmatch(
        r"[a-z0-9]([-a-z0-9]*[a-z0-9])?",
        request.name,
    ) or len(request.name) > 63:
        raise HTTPException(
            status_code=400,
            detail="Invalid Kubernetes Deployment name",
        )

    if not request.image.strip():
        raise HTTPException(
            status_code=400,
            detail="Container image cannot be empty",
        )

    # Load the backend Pod's ServiceAccount credentials
    config.load_incluster_config()

    # Create the Kubernetes API client
    apps_api = client.AppsV1Api()

    # Define the Kubernetes Deployment
    deployment = client.V1Deployment(
        metadata=client.V1ObjectMeta(name=request.name),
        spec=client.V1DeploymentSpec(
            replicas=request.replicas,
            selector=client.V1LabelSelector(
                match_labels={"app": request.name}
            ),
            template=client.V1PodTemplateSpec(
                metadata=client.V1ObjectMeta(
                    labels={"app": request.name}
                ),
                spec=client.V1PodSpec(
                    automount_service_account_token=False,
                    containers=[
                        client.V1Container(
                            name=request.name,
                            image=request.image,
                        )
                    ],
                ),
            ),
        ),
    )

    try:
        result = apps_api.create_namespaced_deployment(
            namespace=NAMESPACE,
            body=deployment,
        )

        return {
            "message": "Deployment creation accepted",
            "name": result.metadata.name,
            "namespace": NAMESPACE,
            "replicas": request.replicas,
            "status": "Creating",
        }

    except ApiException as error:
        if error.status == 409:
            raise HTTPException(
                status_code=409,
                detail="Deployment already exists",
            )

        if error.status == 403:
            raise HTTPException(
                status_code=403,
                detail="Backend ServiceAccount lacks permission",
            )

        raise HTTPException(
            status_code=502,
            detail="Kubernetes API request failed",
        )