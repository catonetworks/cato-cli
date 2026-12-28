
## CATO-CLI - mutation.licensing.startServiceTrial:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.licensing.startServiceTrial) for documentation on this operation.

### Usage for mutation.licensing.startServiceTrial:

```bash
catocli mutation licensing startServiceTrial -h

catocli mutation licensing startServiceTrial <json>

catocli mutation licensing startServiceTrial --json-file mutation.licensing.startServiceTrial.json

catocli mutation licensing startServiceTrial '{"licensingStartServiceTrialInput":{"durationDays":1,"service":"CATO_SITE"}}'

catocli mutation licensing startServiceTrial '{
    "licensingStartServiceTrialInput": {
        "durationDays": 1,
        "service": "CATO_SITE"
    }
}'
```

#### Operation Arguments for mutation.licensing.startServiceTrial ####

`accountId` [ID] - (required) Identifier of the account in which to perform the operation.
`licensingStartServiceTrialInput` [LicensingStartServiceTrialInput] - (required) Input values for starting the service trial.
