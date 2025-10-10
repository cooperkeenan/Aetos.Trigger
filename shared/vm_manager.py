from azure.identity import DefaultAzureCredential
from azure.mgmt.compute import ComputeManagementClient
import time

class VMManager:
    def __init__(self, subscription_id: str):
        self.subscription_id = subscription_id
        self.credential = DefaultAzureCredential()
        self.compute_client = ComputeManagementClient(self.credential, self.subscription_id)

    def start_vm(self, resource_group: str, vm_name: str, wait: bool = True):
        vm = self.compute_client.virtual_machines.get(resource_group, vm_name, expand='instanceView')
        if not any(s.code == 'PowerState/running' for s in vm.instance_view.statuses):
            op = self.compute_client.virtual_machines.begin_start(resource_group, vm_name)
            if wait:
                op.wait()
            time.sleep(30)  # wait for services to boot
        return True
