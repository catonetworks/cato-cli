
## CATO-CLI - mutation.licensing.addLicenseToManagedAccount:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.licensing.addLicenseToManagedAccount) for documentation on this operation.

### Usage for mutation.licensing.addLicenseToManagedAccount:

```bash
catocli mutation licensing addLicenseToManagedAccount -h

catocli mutation licensing addLicenseToManagedAccount <json>

catocli mutation licensing addLicenseToManagedAccount --json-file mutation.licensing.addLicenseToManagedAccount.json

catocli mutation licensing addLicenseToManagedAccount '{"addLicenseToManagedAccountInput":{"bw":1,"licenseId":"id","managedAccountId":"id","users":1}}'

catocli mutation licensing addLicenseToManagedAccount '{
    "addLicenseToManagedAccountInput": {
        "bw": 1,
        "licenseId": "id",
        "managedAccountId": "id",
        "users": 1
    }
}'
```

#### Operation Arguments for mutation.licensing.addLicenseToManagedAccount ####

`accountId` [ID] - (required) Identifier of the account in which to perform the operation.
`addLicenseToManagedAccountInput` [AddLicenseToManagedAccountInput] - (required) Input for the add-license-to-managed-account operation.
