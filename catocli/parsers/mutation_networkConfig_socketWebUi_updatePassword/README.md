
## CATO-CLI - mutation.networkConfig.socketWebUi.updatePassword:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.networkConfig.socketWebUi.updatePassword) for documentation on this operation.

### Usage for mutation.networkConfig.socketWebUi.updatePassword:

```bash
catocli mutation networkConfig socketWebUi updatePassword -h

catocli mutation networkConfig socketWebUi updatePassword <json>

catocli mutation networkConfig socketWebUi updatePassword --json-file mutation.networkConfig.socketWebUi.updatePassword.json

catocli mutation networkConfig socketWebUi updatePassword '{"networkConfigSocketWebUiUpdatePasswordInput":{"currentPassword":"replace-with-your-secret","newPassword":"replace-with-your-secret","socket":{"by":"ID","input":"string"}}}'

catocli mutation networkConfig socketWebUi updatePassword '{
    "networkConfigSocketWebUiUpdatePasswordInput": {
        "currentPassword": "replace-with-your-secret",
        "newPassword": "replace-with-your-secret",
        "socket": {
            "by": "ID",
            "input": "string"
        }
    }
}'
```

#### Operation Arguments for mutation.networkConfig.socketWebUi.updatePassword ####

`accountId` [ID] - (required) ID of the account whose network configuration is modified.
`networkConfigSocketWebUiUpdatePasswordInput` [NetworkConfigSocketWebUiUpdatePasswordInput] - (required) Socket reference and current and new WebUI passwords.
