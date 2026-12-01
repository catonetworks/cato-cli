
## CATO-CLI - mutation.externalAccess.updatePartnerAccessRequest:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.externalAccess.updatePartnerAccessRequest) for documentation on this operation.

### Usage for mutation.externalAccess.updatePartnerAccessRequest:

```bash
catocli mutation externalAccess updatePartnerAccessRequest -h

catocli mutation externalAccess updatePartnerAccessRequest <json>

catocli mutation externalAccess updatePartnerAccessRequest --json-file mutation.externalAccess.updatePartnerAccessRequest.json

catocli mutation externalAccess updatePartnerAccessRequest '{"externalAccessUpdatePartnerAccessRequestInput":{"admins":[{"by":"ID","input":"string"}],"expirationDate":"2026-01-02T15:04:05Z","groups":[{"by":"ID","input":"string"}],"invitationId":"id","roles":[{"by":"ID","input":"string"}]}}'

catocli mutation externalAccess updatePartnerAccessRequest '{
    "externalAccessUpdatePartnerAccessRequestInput": {
        "admins": [
            {
                "by": "ID",
                "input": "string"
            }
        ],
        "expirationDate": "2026-01-02T15:04:05Z",
        "groups": [
            {
                "by": "ID",
                "input": "string"
            }
        ],
        "invitationId": "id",
        "roles": [
            {
                "by": "ID",
                "input": "string"
            }
        ]
    }
}'
```

#### Operation Arguments for mutation.externalAccess.updatePartnerAccessRequest ####

`accountId` [ID] - (required) ID of the account in which to manage external access requests.
`externalAccessUpdatePartnerAccessRequestInput` [ExternalAccessUpdatePartnerAccessRequestInput] - (required) N/A
