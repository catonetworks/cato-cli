
## CATO-CLI - query.xdr.story:
[Click here](https://api.catonetworks.com/documentation/#query-query.xdr.story) for documentation on this operation.

### Usage for query.xdr.story:

```bash
catocli query xdr story -h

catocli query xdr story <json>

catocli query xdr story --json-file query.xdr.story.json

catocli query xdr story '{"incidentId":"id","producer":"AnomalyStats","storyId":"id"}'

catocli query xdr story '{
    "incidentId": "id",
    "producer": "AnomalyStats",
    "storyId": "id"
}'
```

#### Operation Arguments for query.xdr.story ####

`accountID` [ID] - (required) ID of the account whose stories to query.
`incidentId` [ID] - (required) ID of an incident in the story. Required with producer when storyId is not supplied.
`producer` [StoryProducerEnum] - (required) The incident producer. Required with incidentId when storyId is not supplied. Default Value: ['AnomalyStats', 'AnomalyEvents', 'AnomalyExperience', 'ThreatHunt', 'ThreatPrevention', 'NetworkMonitor', 'NetworkXDR', 'MicrosoftEndpointDefender', 'CatoEndpointAlert', 'EntraIdAlert']
`storyId` [ID] - (required) ID of the story. Takes precedence over producer and incidentId when supplied.
