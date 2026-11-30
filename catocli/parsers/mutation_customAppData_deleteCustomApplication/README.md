
## CATO-CLI - mutation.customAppData.deleteCustomApplication:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.customAppData.deleteCustomApplication) for documentation on this operation.

### Usage for mutation.customAppData.deleteCustomApplication:

```bash
catocli mutation customAppData deleteCustomApplication -h

catocli mutation customAppData deleteCustomApplication <json>

catocli mutation customAppData deleteCustomApplication --json-file mutation.customAppData.deleteCustomApplication.json

catocli mutation customAppData deleteCustomApplication '{"deleteCustomApplicationInput":{"customApplication":{"by":"ID","input":"string"}}}'

catocli mutation customAppData deleteCustomApplication '{
    "deleteCustomApplicationInput": {
        "customApplication": {
            "by": "ID",
            "input": "string"
        }
    }
}'
```

#### Operation Arguments for mutation.customAppData.deleteCustomApplication ####

`accountId` [ID] - (required) The ID of the account that owns the custom applications.
`deleteCustomApplicationInput` [DeleteCustomApplicationInput] - (required) Reference to the custom application to delete.
