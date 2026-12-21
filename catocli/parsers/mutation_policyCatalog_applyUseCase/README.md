
## CATO-CLI - mutation.policyCatalog.applyUseCase:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.policyCatalog.applyUseCase) for documentation on this operation.

### Usage for mutation.policyCatalog.applyUseCase:

```bash
catocli mutation policyCatalog applyUseCase -h

catocli mutation policyCatalog applyUseCase <json>

catocli mutation policyCatalog applyUseCase --json-file mutation.policyCatalog.applyUseCase.json

catocli mutation policyCatalog applyUseCase '{"policyCatalogApplyUseCaseInput":{"inputValues":[{"id":"id","values":["string1","string2"]}],"mode":"PUBLISH","useCaseId":"id","version":"string"}}'

catocli mutation policyCatalog applyUseCase '{
    "policyCatalogApplyUseCaseInput": {
        "inputValues": [
            {
                "id": "id",
                "values": [
                    "string1",
                    "string2"
                ]
            }
        ],
        "mode": "PUBLISH",
        "useCaseId": "id",
        "version": "string"
    }
}'
```

#### Operation Arguments for mutation.policyCatalog.applyUseCase ####

`accountId` [ID] - (required) N/A
`policyCatalogApplyUseCaseInput` [PolicyCatalogApplyUseCaseInput] - (required) N/A
