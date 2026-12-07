# Kubernetes 01. List pods with the official "kubernetes" Python package.
# HOW IT WORKS:
#   1. config.load_kube_config() reads your kubeconfig file (~/.kube/config), the same file kubectl uses.
#   2. client.CoreV1Api().list_pod_for_all_namespaces() asks the cluster for all pods (read-only).
#   3. summarize_pod() picks out name, namespace, phase (Running, Pending...) and restart count.
#
# SETUP (we used a virtualenv because the system Python blocks global installs):
#   python3 -m venv ~/k8s-practice-venv
#   ~/k8s-practice-venv/bin/pip install kubernetes
#   ~/k8s-practice-venv/bin/python k8s_01_list_pods.py
#
# The test runs WITHOUT a cluster: it builds fake pod objects with the package's own classes.
# The live call only runs when you set RUN_LIVE=1, so a normal run never touches a cluster.

import os

from kubernetes import client, config
from kubernetes.client import V1ContainerStatus, V1ObjectMeta, V1Pod, V1PodStatus


def summarize_pod(pod):
    # pod is a V1Pod object. Its fields are pod.metadata, pod.status, and so on.
    restarts = 0
    for container in pod.status.container_statuses or []:
        restarts = restarts + container.restart_count
    return {
        "name": pod.metadata.name,
        "namespace": pod.metadata.namespace,
        "phase": pod.status.phase,
        "restarts": restarts,
    }


def list_pods_summary():
    config.load_kube_config()                       # reads ~/.kube/config
    v1 = client.CoreV1Api()
    pod_list = v1.list_pod_for_all_namespaces(watch=False)
    return [summarize_pod(pod) for pod in pod_list.items]


def fake_pod(name, namespace, phase, restarts):
    # Build a V1Pod in code, the same type the real API returns.
    container = V1ContainerStatus(
        name="app", image="app:1.0", image_id="app@sha256:0",
        ready=True, restart_count=restarts, started=True,
    )
    return V1Pod(
        metadata=V1ObjectMeta(name=name, namespace=namespace),
        status=V1PodStatus(phase=phase, container_statuses=[container]),
    )


def main():
    pods = [
        fake_pod("web-1", "prod", "Running", 0),
        fake_pod("web-2", "prod", "Running", 3),
        fake_pod("batch-9", "dev", "Pending", 1),
    ]
    rows = [summarize_pod(p) for p in pods]
    ok = (
        len(rows) == 3
        and rows[0]["name"] == "web-1"
        and rows[1]["restarts"] == 3
        and rows[2]["phase"] == "Pending"
    )
    print("PASS" if ok else "FAIL")

    if os.environ.get("RUN_LIVE") == "1":
        for row in list_pods_summary():
            print(row)


if __name__ == "__main__":
    main()
