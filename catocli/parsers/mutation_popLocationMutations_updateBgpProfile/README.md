
## CATO-CLI - mutation.popLocationMutations.updateBgpProfile:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.popLocationMutations.updateBgpProfile) for documentation on this operation.

### Usage for mutation.popLocationMutations.updateBgpProfile:

```bash
catocli mutation popLocationMutations updateBgpProfile -h

catocli mutation popLocationMutations updateBgpProfile <json>

catocli mutation popLocationMutations updateBgpProfile --json-file mutation.popLocationMutations.updateBgpProfile.json

catocli mutation popLocationMutations updateBgpProfile '{"popLocationUpdateBgpProfileInput":{"communities":[{"from":64512,"to":64512}],"description":"string","id":"id","name":"string"}}'

catocli mutation popLocationMutations updateBgpProfile '{
    "popLocationUpdateBgpProfileInput": {
        "communities": [
            {
                "from": 64512,
                "to": 64512
            }
        ],
        "description": "string",
        "id": "id",
        "name": "string"
    }
}'
```

#### Operation Arguments for mutation.popLocationMutations.updateBgpProfile ####

`accountId` [ID] - (required) ID of the account whose allocated IPs and BGP profiles are changed.
`popLocationUpdateBgpProfileInput` [PopLocationUpdateBgpProfileInput] - (required) ID of the profile to update and the fields to change.
