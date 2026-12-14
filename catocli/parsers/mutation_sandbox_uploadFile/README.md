
## CATO-CLI - mutation.sandbox.uploadFile:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.sandbox.uploadFile) for documentation on this operation.

### Usage for mutation.sandbox.uploadFile:

```bash
catocli mutation sandbox uploadFile -h

catocli mutation sandbox uploadFile <json>

catocli mutation sandbox uploadFile --json-file mutation.sandbox.uploadFile.json

catocli mutation sandbox uploadFile '{"uploadFileInput":{"fileName":"string"}}'

catocli mutation sandbox uploadFile '{
    "uploadFileInput": {
        "fileName": "string"
    }
}'
```

#### Operation Arguments for mutation.sandbox.uploadFile ####

`accountId` [ID] - (required) Account whose sandbox reports are accessed.
`uploadFileInput` [UploadFileInput] - (required) Name of the file to upload.
