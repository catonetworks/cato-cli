
## CATO-CLI - mutation.popLocationMutations.updateAllocatedIpDescription:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.popLocationMutations.updateAllocatedIpDescription) for documentation on this operation.

### Usage for mutation.popLocationMutations.updateAllocatedIpDescription:

```bash
catocli mutation popLocationMutations updateAllocatedIpDescription -h

catocli mutation popLocationMutations updateAllocatedIpDescription <json>

catocli mutation popLocationMutations updateAllocatedIpDescription --json-file mutation.popLocationMutations.updateAllocatedIpDescription.json

catocli mutation popLocationMutations updateAllocatedIpDescription '{"popLocationUpdateAllocatedIpDescriptionInput":{"description":"string","ip":"192.0.2.1"}}'

catocli mutation popLocationMutations updateAllocatedIpDescription '{
    "popLocationUpdateAllocatedIpDescriptionInput": {
        "description": "string",
        "ip": "192.0.2.1"
    }
}'
```

#### Operation Arguments for mutation.popLocationMutations.updateAllocatedIpDescription ####

`accountId` [ID] - (required) ID of the account whose allocated IPs and BGP profiles are changed.
`popLocationUpdateAllocatedIpDescriptionInput` [PopLocationUpdateAllocatedIpDescriptionInput] - (required) The allocated IP address and its new description.
