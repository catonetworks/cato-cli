
## CATO-CLI - mutation.xdr.analystFeedback:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.xdr.analystFeedback) for documentation on this operation.

### Usage for mutation.xdr.analystFeedback:

```bash
catocli mutation xdr analystFeedback -h

catocli mutation xdr analystFeedback <json>

catocli mutation xdr analystFeedback --json-file mutation.xdr.analystFeedback.json

catocli mutation xdr analystFeedback '{"analystFeedbackInput":{"additionalInfo":"string","severity":"High","status":"Open","storyId":"id","threatClassification":"string","threatType":{"details":"string","name":"string","recommendedAction":"string"},"verdict":"Suspicious"}}'

catocli mutation xdr analystFeedback '{
    "analystFeedbackInput": {
        "additionalInfo": "string",
        "severity": "High",
        "status": "Open",
        "storyId": "id",
        "threatClassification": "string",
        "threatType": {
            "details": "string",
            "name": "string",
            "recommendedAction": "string"
        },
        "verdict": "Suspicious"
    }
}'
```

#### Operation Arguments for mutation.xdr.analystFeedback ####

`accountId` [ID] - (required) ID of the account whose stories to update.
`analystFeedbackInput` [AnalystFeedbackInput] - (required) The story ID and feedback values to save.
