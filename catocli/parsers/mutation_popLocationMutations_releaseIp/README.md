
## CATO-CLI - mutation.popLocationMutations.releaseIp:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.popLocationMutations.releaseIp) for documentation on this operation.

### Usage for mutation.popLocationMutations.releaseIp:

```bash
catocli mutation popLocationMutations releaseIp -h

catocli mutation popLocationMutations releaseIp <json>

catocli mutation popLocationMutations releaseIp --json-file mutation.popLocationMutations.releaseIp.json

catocli mutation popLocationMutations releaseIp '{"popLocationReleaseIpInput":{"ip":"192.0.2.1","type":"SYSTEM"}}'

catocli mutation popLocationMutations releaseIp '{
    "popLocationReleaseIpInput": {
        "ip": "192.0.2.1",
        "type": "SYSTEM"
    }
}'
```

#### Operation Arguments for mutation.popLocationMutations.releaseIp ####

`accountId` [ID] - (required) ID of the account whose allocated IPs and BGP profiles are changed.
`popLocationReleaseIpInput` [PopLocationReleaseIpInput] - (required) The allocated IP address to release.
