
## CATO-CLI - mutation.sandbox.deleteReport:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.sandbox.deleteReport) for documentation on this operation.

### Usage for mutation.sandbox.deleteReport:

```bash
catocli mutation sandbox deleteReport -h

catocli mutation sandbox deleteReport <json>

catocli mutation sandbox deleteReport --json-file mutation.sandbox.deleteReport.json

catocli mutation sandbox deleteReport '{"deleteReportInput":{"fileHash":"string"}}'

catocli mutation sandbox deleteReport '{
    "deleteReportInput": {
        "fileHash": "string"
    }
}'
```

#### Operation Arguments for mutation.sandbox.deleteReport ####

`accountId` [ID] - (required) Account whose sandbox reports are accessed.
`deleteReportInput` [DeleteReportInput] - (required) SHA-256 hash identifying the report to delete in this account.
