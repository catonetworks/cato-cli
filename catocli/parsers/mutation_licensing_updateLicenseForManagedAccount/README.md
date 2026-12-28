
## CATO-CLI - mutation.licensing.updateLicenseForManagedAccount:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.licensing.updateLicenseForManagedAccount) for documentation on this operation.

### Usage for mutation.licensing.updateLicenseForManagedAccount:

```bash
catocli mutation licensing updateLicenseForManagedAccount -h

catocli mutation licensing updateLicenseForManagedAccount <json>

catocli mutation licensing updateLicenseForManagedAccount --json-file mutation.licensing.updateLicenseForManagedAccount.json

catocli mutation licensing updateLicenseForManagedAccount '{"updateLicenseForManagedAccountInput":{"bw":1,"licenseId":"id","managedAccountId":"id","users":1}}'

catocli mutation licensing updateLicenseForManagedAccount '{
    "updateLicenseForManagedAccountInput": {
        "bw": 1,
        "licenseId": "id",
        "managedAccountId": "id",
        "users": 1
    }
}'
```

#### Operation Arguments for mutation.licensing.updateLicenseForManagedAccount ####

`accountId` [ID] - (required) Identifier of the account in which to perform the operation.
`updateLicenseForManagedAccountInput` [UpdateLicenseForManagedAccountInput] - (required) Input for the update-license-for-managed-account operation.
