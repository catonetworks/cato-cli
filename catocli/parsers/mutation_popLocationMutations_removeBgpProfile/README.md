
## CATO-CLI - mutation.popLocationMutations.removeBgpProfile:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.popLocationMutations.removeBgpProfile) for documentation on this operation.

### Usage for mutation.popLocationMutations.removeBgpProfile:

```bash
catocli mutation popLocationMutations removeBgpProfile -h

catocli mutation popLocationMutations removeBgpProfile <json>

catocli mutation popLocationMutations removeBgpProfile --json-file mutation.popLocationMutations.removeBgpProfile.json

catocli mutation popLocationMutations removeBgpProfile '{"bgpProfileId":"id"}'

catocli mutation popLocationMutations removeBgpProfile '{
    "bgpProfileId": "id"
}'
```

#### Operation Arguments for mutation.popLocationMutations.removeBgpProfile ####

`accountId` [ID] - (required) ID of the account whose allocated IPs and BGP profiles are changed.
`bgpProfileId` [ID] - (required) ID of the BGP profile to delete.
