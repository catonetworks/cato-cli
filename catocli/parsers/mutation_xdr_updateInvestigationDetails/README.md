
## CATO-CLI - mutation.xdr.updateInvestigationDetails:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.xdr.updateInvestigationDetails) for documentation on this operation.

### Usage for mutation.xdr.updateInvestigationDetails:

```bash
catocli mutation xdr updateInvestigationDetails -h

catocli mutation xdr updateInvestigationDetails <json>

catocli mutation xdr updateInvestigationDetails --json-file mutation.xdr.updateInvestigationDetails.json

catocli mutation xdr updateInvestigationDetails '{"updateInvestigationDetailsInput":{"investigationStatus":"string","managedServiceTicketLink":"string","storyId":"id"}}'

catocli mutation xdr updateInvestigationDetails '{
    "updateInvestigationDetailsInput": {
        "investigationStatus": "string",
        "managedServiceTicketLink": "string",
        "storyId": "id"
    }
}'
```

#### Operation Arguments for mutation.xdr.updateInvestigationDetails ####

`accountId` [ID] - (required) ID of the account whose stories to update.
`updateInvestigationDetailsInput` [UpdateInvestigationDetailsInput] - (required) The story ID and investigation values to update.
