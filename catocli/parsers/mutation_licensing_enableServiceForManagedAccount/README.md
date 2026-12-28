
## CATO-CLI - mutation.licensing.enableServiceForManagedAccount:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.licensing.enableServiceForManagedAccount) for documentation on this operation.

### Usage for mutation.licensing.enableServiceForManagedAccount:

```bash
catocli mutation licensing enableServiceForManagedAccount -h

catocli mutation licensing enableServiceForManagedAccount <json>

catocli mutation licensing enableServiceForManagedAccount --json-file mutation.licensing.enableServiceForManagedAccount.json

catocli mutation licensing enableServiceForManagedAccount '{"enableServiceForManagedAccountInput":{"managedAccountId":"id","service":"CATO_SITE"}}'

catocli mutation licensing enableServiceForManagedAccount '{
    "enableServiceForManagedAccountInput": {
        "managedAccountId": "id",
        "service": "CATO_SITE"
    }
}'
```

#### Operation Arguments for mutation.licensing.enableServiceForManagedAccount ####

`accountId` [ID] - (required) Identifier of the account in which to perform the operation.
`enableServiceForManagedAccountInput` [EnableServiceForManagedAccountInput] - (required) Input for the enable-service-for-managed-account operation.
