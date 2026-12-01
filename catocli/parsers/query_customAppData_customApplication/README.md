
## CATO-CLI - query.customAppData.customApplication:
[Click here](https://api.catonetworks.com/documentation/#query-query.customAppData.customApplication) for documentation on this operation.

### Usage for query.customAppData.customApplication:

```bash
catocli query customAppData customApplication -h

catocli query customAppData customApplication <json>

catocli query customAppData customApplication --json-file query.customAppData.customApplication.json

catocli query customAppData customApplication '{"customApplicationRefInput":{"by":"ID","input":"string"}}'

catocli query customAppData customApplication '{
    "customApplicationRefInput": {
        "by": "ID",
        "input": "string"
    }
}'
```

#### Operation Arguments for query.customAppData.customApplication ####

`accountId` [ID] - (required) The ID of the account that owns the custom applications.
`customApplicationRefInput` [CustomApplicationRefInput] - (required) Reference to the custom application, by ID or by name.
