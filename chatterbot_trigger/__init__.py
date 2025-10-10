# chatterbot_trigger/__init__.py
import azure.functions as func
from shared.vm_manager import VMManager
from shared.request_forwarder import RequestForwarder
from shared.config import SUBSCRIPTION_ID, RESOURCE_GROUP, VM_CONFIG
import time
import json
import requests


def wait_for_service(url: str, timeout: int = 60):
    """Wait until the target service is reachable or timeout."""
    start = time.time()
    while time.time() - start < timeout:
        try:
            res = requests.get(url, timeout=3)
            if res.status_code in (200, 404):  # service responding
                return True
        except requests.exceptions.RequestException:
            pass
        time.sleep(5)
    raise TimeoutError(f"Service {url} not reachable after {timeout}s")


def main(req: func.HttpRequest) -> func.HttpResponse:
    try:
        leads = req.get_json()

        vm_info = VM_CONFIG["chatterbot"]
        vm_manager = VMManager(SUBSCRIPTION_ID)

        # Start VM if not running
        vm_manager.start_vm(RESOURCE_GROUP, vm_info["name"])

        # Wait for service (use health endpoint or root if not available)
        service_url = vm_info["forward_url"].rsplit("/", 1)[0]
        wait_for_service(service_url)

        # Forward payload to chatterbot API
        forwarder = RequestForwarder(service_url)
        endpoint = vm_info["forward_url"].rsplit("/", 1)[1]
        response = forwarder.forward(endpoint, leads)

        return func.HttpResponse(response.text, status_code=response.status_code)

    except Exception as e:
        return func.HttpResponse(f"Error: {str(e)}", status_code=500)
