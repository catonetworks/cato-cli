
## CATO-CLI - mutation.popLocationMutations.removeAllocatedIp:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.popLocationMutations.removeAllocatedIp) for documentation on this operation.

### Usage for mutation.popLocationMutations.removeAllocatedIp:

```bash
catocli mutation popLocationMutations removeAllocatedIp -h

catocli mutation popLocationMutations removeAllocatedIp <json>

catocli mutation popLocationMutations removeAllocatedIp --json-file mutation.popLocationMutations.removeAllocatedIp.json

catocli mutation popLocationMutations removeAllocatedIp '{"popLocationRemoveAllocatedIpInput":{"ip":"192.0.2.1","type":"SYSTEM"}}'

catocli mutation popLocationMutations removeAllocatedIp '{
    "popLocationRemoveAllocatedIpInput": {
        "ip": "192.0.2.1",
        "type": "SYSTEM"
    }
}'
```

#### Operation Arguments for mutation.popLocationMutations.removeAllocatedIp ####

`accountId` [ID] - (required) ID of the account whose allocated IPs and BGP profiles are changed.
`popLocationRemoveAllocatedIpInput` [PopLocationRemoveAllocatedIpInput] - (required) The allocated IP address to release.
