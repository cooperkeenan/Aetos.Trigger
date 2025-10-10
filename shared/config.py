import os

SUBSCRIPTION_ID = os.getenv("AZURE_SUBSCRIPTION_ID", "37035190-2489-46aa-bc55-ccc9fc751ead")
RESOURCE_GROUP = os.getenv("AZURE_RESOURCE_GROUP", "AETOS-DEV-RG")

VM_CONFIG = {
    "chatterbot": {
        "name": "aetos-dev-vm",
        "forward_url": "http://10.0.1.4:5000/leads/batch"
    },
    "searcher": {
        "name": "aetos-search-vm",
        "forward_url": "http://10.0.2.5:5000/search"
    }
}
