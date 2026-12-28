
from ..customParserApiClient import createRequest, get_help
from ...Utils.help_formatter import CustomSubparserHelpFormatter

def mutation_networkConfig_parse(mutation_subparsers):
    mutation_networkConfig_parser = mutation_subparsers.add_parser('networkConfig', 
            help='networkConfig() mutation operation', 
            usage=get_help("mutation_networkConfig"), formatter_class=CustomSubparserHelpFormatter)

    def _show_mutation_networkConfig_help(args, configuration=None):
        """Show help when mutation_networkConfig is called without subcommand"""
        print("\ncatocli mutation networkConfig <subcommand> [options]")
        print("\nAvailable subcommands:")
        print("  connectionSla                  connectionSla operation\n  dhcp                           dhcp operation\n  dns                            dns operation\n  snmp                           snmp operation\n  bandwidthManagement            bandwidthManagement operation\n  socketWebUi                    socketWebUi operation")
        print("\nFor help on a specific subcommand:")
        print("  catocli mutation networkConfig <subcommand> -h")
        return None

    mutation_networkConfig_subparsers = mutation_networkConfig_parser.add_subparsers()
    mutation_networkConfig_parser.set_defaults(func=_show_mutation_networkConfig_help)

    mutation_networkConfig_connectionSla_parser = mutation_networkConfig_subparsers.add_parser('connectionSla', 
            help='connectionSla() networkConfig operation', 
            usage=get_help("mutation_networkConfig_connectionSla"))

    def _show_mutation_networkConfig_connectionSla_help(args, configuration=None):
        """Show help when mutation_networkConfig_connectionSla is called without subcommand"""
        print("\ncatocli mutation networkConfig connectionSla <subcommand> [options]")
        print("\nAvailable subcommands:")
        print("  updateSettings                 updateSettings operation\n  updateSiteSettings             updateSiteSettings operation")
        print("\nFor help on a specific subcommand:")
        print("  catocli mutation networkConfig connectionSla <subcommand> -h")
        return None

    mutation_networkConfig_connectionSla_subparsers = mutation_networkConfig_connectionSla_parser.add_subparsers()
    mutation_networkConfig_connectionSla_parser.set_defaults(func=_show_mutation_networkConfig_connectionSla_help)

    mutation_networkConfig_connectionSla_updateSettings_parser = mutation_networkConfig_connectionSla_subparsers.add_parser('updateSettings', 
            help='updateSettings() connectionSla operation', 
            usage=get_help("mutation_networkConfig_connectionSla_updateSettings"))

    mutation_networkConfig_connectionSla_updateSettings_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_connectionSla_updateSettings_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_connectionSla_updateSettings_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_connectionSla_updateSettings_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_connectionSla_updateSettings_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_connectionSla_updateSettings_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_connectionSla_updateSettings_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_connectionSla_updateSettings_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_connectionSla_updateSettings_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_connectionSla_updateSettings_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_connectionSla_updateSettings_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_connectionSla_updateSettings_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_connectionSla_updateSettings_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_connectionSla_updateSettings_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_connectionSla_updateSettings_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.connectionSla.updateSettings')

    mutation_networkConfig_connectionSla_updateSiteSettings_parser = mutation_networkConfig_connectionSla_subparsers.add_parser('updateSiteSettings', 
            help='updateSiteSettings() connectionSla operation', 
            usage=get_help("mutation_networkConfig_connectionSla_updateSiteSettings"))

    mutation_networkConfig_connectionSla_updateSiteSettings_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_connectionSla_updateSiteSettings_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_connectionSla_updateSiteSettings_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_connectionSla_updateSiteSettings_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_connectionSla_updateSiteSettings_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_connectionSla_updateSiteSettings_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_connectionSla_updateSiteSettings_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_connectionSla_updateSiteSettings_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_connectionSla_updateSiteSettings_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_connectionSla_updateSiteSettings_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_connectionSla_updateSiteSettings_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_connectionSla_updateSiteSettings_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_connectionSla_updateSiteSettings_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_connectionSla_updateSiteSettings_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_connectionSla_updateSiteSettings_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.connectionSla.updateSiteSettings')

    mutation_networkConfig_dhcp_parser = mutation_networkConfig_subparsers.add_parser('dhcp', 
            help='dhcp() networkConfig operation', 
            usage=get_help("mutation_networkConfig_dhcp"))

    def _show_mutation_networkConfig_dhcp_help(args, configuration=None):
        """Show help when mutation_networkConfig_dhcp is called without subcommand"""
        print("\ncatocli mutation networkConfig dhcp <subcommand> [options]")
        print("\nAvailable subcommands:")
        print("  updateSettings                 updateSettings operation\n  createOption                   createOption operation\n  updateOption                   updateOption operation\n  deleteOption                   deleteOption operation\n  setOption                      setOption operation\n  createRelayGroup               createRelayGroup operation\n  updateRelayGroup               updateRelayGroup operation\n  deleteRelayGroup               deleteRelayGroup operation\n  setRelayGroup                  setRelayGroup operation")
        print("\nFor help on a specific subcommand:")
        print("  catocli mutation networkConfig dhcp <subcommand> -h")
        return None

    mutation_networkConfig_dhcp_subparsers = mutation_networkConfig_dhcp_parser.add_subparsers()
    mutation_networkConfig_dhcp_parser.set_defaults(func=_show_mutation_networkConfig_dhcp_help)

    mutation_networkConfig_dhcp_updateSettings_parser = mutation_networkConfig_dhcp_subparsers.add_parser('updateSettings', 
            help='updateSettings() dhcp operation', 
            usage=get_help("mutation_networkConfig_dhcp_updateSettings"))

    mutation_networkConfig_dhcp_updateSettings_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dhcp_updateSettings_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dhcp_updateSettings_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dhcp_updateSettings_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dhcp_updateSettings_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dhcp_updateSettings_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dhcp_updateSettings_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dhcp_updateSettings_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dhcp_updateSettings_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dhcp_updateSettings_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dhcp_updateSettings_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dhcp_updateSettings_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dhcp_updateSettings_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dhcp_updateSettings_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dhcp_updateSettings_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dhcp.updateSettings')

    mutation_networkConfig_dhcp_createOption_parser = mutation_networkConfig_dhcp_subparsers.add_parser('createOption', 
            help='createOption() dhcp operation', 
            usage=get_help("mutation_networkConfig_dhcp_createOption"))

    mutation_networkConfig_dhcp_createOption_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dhcp_createOption_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dhcp_createOption_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dhcp_createOption_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dhcp_createOption_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dhcp_createOption_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dhcp_createOption_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dhcp_createOption_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dhcp_createOption_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dhcp_createOption_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dhcp_createOption_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dhcp_createOption_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dhcp_createOption_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dhcp_createOption_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dhcp_createOption_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dhcp.createOption')

    mutation_networkConfig_dhcp_updateOption_parser = mutation_networkConfig_dhcp_subparsers.add_parser('updateOption', 
            help='updateOption() dhcp operation', 
            usage=get_help("mutation_networkConfig_dhcp_updateOption"))

    mutation_networkConfig_dhcp_updateOption_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dhcp_updateOption_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dhcp_updateOption_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dhcp_updateOption_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dhcp_updateOption_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dhcp_updateOption_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dhcp_updateOption_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dhcp_updateOption_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dhcp_updateOption_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dhcp_updateOption_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dhcp_updateOption_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dhcp_updateOption_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dhcp_updateOption_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dhcp_updateOption_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dhcp_updateOption_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dhcp.updateOption')

    mutation_networkConfig_dhcp_deleteOption_parser = mutation_networkConfig_dhcp_subparsers.add_parser('deleteOption', 
            help='deleteOption() dhcp operation', 
            usage=get_help("mutation_networkConfig_dhcp_deleteOption"))

    mutation_networkConfig_dhcp_deleteOption_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dhcp_deleteOption_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dhcp_deleteOption_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dhcp_deleteOption_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dhcp_deleteOption_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dhcp_deleteOption_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dhcp_deleteOption_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dhcp_deleteOption_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dhcp_deleteOption_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dhcp_deleteOption_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dhcp_deleteOption_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dhcp_deleteOption_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dhcp_deleteOption_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dhcp_deleteOption_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dhcp_deleteOption_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dhcp.deleteOption')

    mutation_networkConfig_dhcp_setOption_parser = mutation_networkConfig_dhcp_subparsers.add_parser('setOption', 
            help='setOption() dhcp operation', 
            usage=get_help("mutation_networkConfig_dhcp_setOption"))

    mutation_networkConfig_dhcp_setOption_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dhcp_setOption_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dhcp_setOption_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dhcp_setOption_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dhcp_setOption_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dhcp_setOption_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dhcp_setOption_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dhcp_setOption_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dhcp_setOption_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dhcp_setOption_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dhcp_setOption_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dhcp_setOption_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dhcp_setOption_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dhcp_setOption_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dhcp_setOption_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dhcp.setOption')

    mutation_networkConfig_dhcp_createRelayGroup_parser = mutation_networkConfig_dhcp_subparsers.add_parser('createRelayGroup', 
            help='createRelayGroup() dhcp operation', 
            usage=get_help("mutation_networkConfig_dhcp_createRelayGroup"))

    mutation_networkConfig_dhcp_createRelayGroup_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dhcp_createRelayGroup_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dhcp_createRelayGroup_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dhcp_createRelayGroup_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dhcp_createRelayGroup_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dhcp_createRelayGroup_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dhcp_createRelayGroup_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dhcp_createRelayGroup_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dhcp_createRelayGroup_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dhcp_createRelayGroup_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dhcp_createRelayGroup_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dhcp_createRelayGroup_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dhcp_createRelayGroup_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dhcp_createRelayGroup_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dhcp_createRelayGroup_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dhcp.createRelayGroup')

    mutation_networkConfig_dhcp_updateRelayGroup_parser = mutation_networkConfig_dhcp_subparsers.add_parser('updateRelayGroup', 
            help='updateRelayGroup() dhcp operation', 
            usage=get_help("mutation_networkConfig_dhcp_updateRelayGroup"))

    mutation_networkConfig_dhcp_updateRelayGroup_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dhcp_updateRelayGroup_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dhcp_updateRelayGroup_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dhcp_updateRelayGroup_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dhcp_updateRelayGroup_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dhcp_updateRelayGroup_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dhcp_updateRelayGroup_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dhcp_updateRelayGroup_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dhcp_updateRelayGroup_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dhcp_updateRelayGroup_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dhcp_updateRelayGroup_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dhcp_updateRelayGroup_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dhcp_updateRelayGroup_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dhcp_updateRelayGroup_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dhcp_updateRelayGroup_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dhcp.updateRelayGroup')

    mutation_networkConfig_dhcp_deleteRelayGroup_parser = mutation_networkConfig_dhcp_subparsers.add_parser('deleteRelayGroup', 
            help='deleteRelayGroup() dhcp operation', 
            usage=get_help("mutation_networkConfig_dhcp_deleteRelayGroup"))

    mutation_networkConfig_dhcp_deleteRelayGroup_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dhcp_deleteRelayGroup_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dhcp_deleteRelayGroup_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dhcp_deleteRelayGroup_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dhcp_deleteRelayGroup_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dhcp_deleteRelayGroup_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dhcp_deleteRelayGroup_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dhcp_deleteRelayGroup_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dhcp_deleteRelayGroup_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dhcp_deleteRelayGroup_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dhcp_deleteRelayGroup_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dhcp_deleteRelayGroup_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dhcp_deleteRelayGroup_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dhcp_deleteRelayGroup_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dhcp_deleteRelayGroup_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dhcp.deleteRelayGroup')

    mutation_networkConfig_dhcp_setRelayGroup_parser = mutation_networkConfig_dhcp_subparsers.add_parser('setRelayGroup', 
            help='setRelayGroup() dhcp operation', 
            usage=get_help("mutation_networkConfig_dhcp_setRelayGroup"))

    mutation_networkConfig_dhcp_setRelayGroup_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dhcp_setRelayGroup_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dhcp_setRelayGroup_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dhcp_setRelayGroup_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dhcp_setRelayGroup_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dhcp_setRelayGroup_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dhcp_setRelayGroup_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dhcp_setRelayGroup_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dhcp_setRelayGroup_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dhcp_setRelayGroup_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dhcp_setRelayGroup_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dhcp_setRelayGroup_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dhcp_setRelayGroup_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dhcp_setRelayGroup_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dhcp_setRelayGroup_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dhcp.setRelayGroup')

    mutation_networkConfig_dns_parser = mutation_networkConfig_subparsers.add_parser('dns', 
            help='dns() networkConfig operation', 
            usage=get_help("mutation_networkConfig_dns"))

    def _show_mutation_networkConfig_dns_help(args, configuration=None):
        """Show help when mutation_networkConfig_dns is called without subcommand"""
        print("\ncatocli mutation networkConfig dns <subcommand> [options]")
        print("\nAvailable subcommands:")
        print("  updateSettings                 updateSettings operation\n  updateSiteSettings             updateSiteSettings operation\n  removeSiteSettings             removeSiteSettings operation\n  createForwardingRule           createForwardingRule operation\n  updateForwardingRule           updateForwardingRule operation\n  deleteForwardingRule           deleteForwardingRule operation\n  setForwardingRule              setForwardingRule operation\n  createServerSet                createServerSet operation\n  updateServerSet                updateServerSet operation\n  deleteServerSet                deleteServerSet operation\n  ... and 5 more")
        print("\nFor help on a specific subcommand:")
        print("  catocli mutation networkConfig dns <subcommand> -h")
        return None

    mutation_networkConfig_dns_subparsers = mutation_networkConfig_dns_parser.add_subparsers()
    mutation_networkConfig_dns_parser.set_defaults(func=_show_mutation_networkConfig_dns_help)

    mutation_networkConfig_dns_updateSettings_parser = mutation_networkConfig_dns_subparsers.add_parser('updateSettings', 
            help='updateSettings() dns operation', 
            usage=get_help("mutation_networkConfig_dns_updateSettings"))

    mutation_networkConfig_dns_updateSettings_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dns_updateSettings_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dns_updateSettings_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dns_updateSettings_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dns_updateSettings_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dns_updateSettings_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dns_updateSettings_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dns_updateSettings_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dns_updateSettings_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dns_updateSettings_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dns_updateSettings_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dns_updateSettings_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dns_updateSettings_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dns_updateSettings_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dns_updateSettings_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dns.updateSettings')

    mutation_networkConfig_dns_updateSiteSettings_parser = mutation_networkConfig_dns_subparsers.add_parser('updateSiteSettings', 
            help='updateSiteSettings() dns operation', 
            usage=get_help("mutation_networkConfig_dns_updateSiteSettings"))

    mutation_networkConfig_dns_updateSiteSettings_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dns_updateSiteSettings_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dns_updateSiteSettings_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dns_updateSiteSettings_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dns_updateSiteSettings_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dns_updateSiteSettings_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dns_updateSiteSettings_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dns_updateSiteSettings_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dns_updateSiteSettings_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dns_updateSiteSettings_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dns_updateSiteSettings_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dns_updateSiteSettings_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dns_updateSiteSettings_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dns_updateSiteSettings_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dns_updateSiteSettings_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dns.updateSiteSettings')

    mutation_networkConfig_dns_removeSiteSettings_parser = mutation_networkConfig_dns_subparsers.add_parser('removeSiteSettings', 
            help='removeSiteSettings() dns operation', 
            usage=get_help("mutation_networkConfig_dns_removeSiteSettings"))

    mutation_networkConfig_dns_removeSiteSettings_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dns_removeSiteSettings_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dns_removeSiteSettings_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dns_removeSiteSettings_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dns_removeSiteSettings_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dns_removeSiteSettings_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dns_removeSiteSettings_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dns_removeSiteSettings_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dns_removeSiteSettings_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dns_removeSiteSettings_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dns_removeSiteSettings_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dns_removeSiteSettings_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dns_removeSiteSettings_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dns_removeSiteSettings_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dns_removeSiteSettings_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dns.removeSiteSettings')

    mutation_networkConfig_dns_createForwardingRule_parser = mutation_networkConfig_dns_subparsers.add_parser('createForwardingRule', 
            help='createForwardingRule() dns operation', 
            usage=get_help("mutation_networkConfig_dns_createForwardingRule"))

    mutation_networkConfig_dns_createForwardingRule_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dns_createForwardingRule_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dns_createForwardingRule_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dns_createForwardingRule_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dns_createForwardingRule_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dns_createForwardingRule_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dns_createForwardingRule_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dns_createForwardingRule_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dns_createForwardingRule_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dns_createForwardingRule_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dns_createForwardingRule_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dns_createForwardingRule_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dns_createForwardingRule_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dns_createForwardingRule_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dns_createForwardingRule_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dns.createForwardingRule')

    mutation_networkConfig_dns_updateForwardingRule_parser = mutation_networkConfig_dns_subparsers.add_parser('updateForwardingRule', 
            help='updateForwardingRule() dns operation', 
            usage=get_help("mutation_networkConfig_dns_updateForwardingRule"))

    mutation_networkConfig_dns_updateForwardingRule_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dns_updateForwardingRule_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dns_updateForwardingRule_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dns_updateForwardingRule_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dns_updateForwardingRule_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dns_updateForwardingRule_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dns_updateForwardingRule_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dns_updateForwardingRule_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dns_updateForwardingRule_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dns_updateForwardingRule_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dns_updateForwardingRule_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dns_updateForwardingRule_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dns_updateForwardingRule_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dns_updateForwardingRule_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dns_updateForwardingRule_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dns.updateForwardingRule')

    mutation_networkConfig_dns_deleteForwardingRule_parser = mutation_networkConfig_dns_subparsers.add_parser('deleteForwardingRule', 
            help='deleteForwardingRule() dns operation', 
            usage=get_help("mutation_networkConfig_dns_deleteForwardingRule"))

    mutation_networkConfig_dns_deleteForwardingRule_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dns_deleteForwardingRule_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dns_deleteForwardingRule_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dns_deleteForwardingRule_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dns_deleteForwardingRule_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dns_deleteForwardingRule_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dns_deleteForwardingRule_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dns_deleteForwardingRule_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dns_deleteForwardingRule_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dns_deleteForwardingRule_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dns_deleteForwardingRule_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dns_deleteForwardingRule_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dns_deleteForwardingRule_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dns_deleteForwardingRule_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dns_deleteForwardingRule_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dns.deleteForwardingRule')

    mutation_networkConfig_dns_setForwardingRule_parser = mutation_networkConfig_dns_subparsers.add_parser('setForwardingRule', 
            help='setForwardingRule() dns operation', 
            usage=get_help("mutation_networkConfig_dns_setForwardingRule"))

    mutation_networkConfig_dns_setForwardingRule_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dns_setForwardingRule_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dns_setForwardingRule_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dns_setForwardingRule_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dns_setForwardingRule_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dns_setForwardingRule_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dns_setForwardingRule_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dns_setForwardingRule_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dns_setForwardingRule_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dns_setForwardingRule_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dns_setForwardingRule_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dns_setForwardingRule_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dns_setForwardingRule_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dns_setForwardingRule_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dns_setForwardingRule_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dns.setForwardingRule')

    mutation_networkConfig_dns_createServerSet_parser = mutation_networkConfig_dns_subparsers.add_parser('createServerSet', 
            help='createServerSet() dns operation', 
            usage=get_help("mutation_networkConfig_dns_createServerSet"))

    mutation_networkConfig_dns_createServerSet_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dns_createServerSet_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dns_createServerSet_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dns_createServerSet_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dns_createServerSet_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dns_createServerSet_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dns_createServerSet_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dns_createServerSet_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dns_createServerSet_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dns_createServerSet_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dns_createServerSet_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dns_createServerSet_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dns_createServerSet_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dns_createServerSet_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dns_createServerSet_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dns.createServerSet')

    mutation_networkConfig_dns_updateServerSet_parser = mutation_networkConfig_dns_subparsers.add_parser('updateServerSet', 
            help='updateServerSet() dns operation', 
            usage=get_help("mutation_networkConfig_dns_updateServerSet"))

    mutation_networkConfig_dns_updateServerSet_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dns_updateServerSet_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dns_updateServerSet_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dns_updateServerSet_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dns_updateServerSet_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dns_updateServerSet_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dns_updateServerSet_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dns_updateServerSet_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dns_updateServerSet_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dns_updateServerSet_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dns_updateServerSet_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dns_updateServerSet_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dns_updateServerSet_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dns_updateServerSet_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dns_updateServerSet_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dns.updateServerSet')

    mutation_networkConfig_dns_deleteServerSet_parser = mutation_networkConfig_dns_subparsers.add_parser('deleteServerSet', 
            help='deleteServerSet() dns operation', 
            usage=get_help("mutation_networkConfig_dns_deleteServerSet"))

    mutation_networkConfig_dns_deleteServerSet_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dns_deleteServerSet_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dns_deleteServerSet_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dns_deleteServerSet_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dns_deleteServerSet_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dns_deleteServerSet_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dns_deleteServerSet_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dns_deleteServerSet_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dns_deleteServerSet_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dns_deleteServerSet_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dns_deleteServerSet_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dns_deleteServerSet_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dns_deleteServerSet_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dns_deleteServerSet_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dns_deleteServerSet_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dns.deleteServerSet')

    mutation_networkConfig_dns_setServerSet_parser = mutation_networkConfig_dns_subparsers.add_parser('setServerSet', 
            help='setServerSet() dns operation', 
            usage=get_help("mutation_networkConfig_dns_setServerSet"))

    mutation_networkConfig_dns_setServerSet_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dns_setServerSet_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dns_setServerSet_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dns_setServerSet_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dns_setServerSet_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dns_setServerSet_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dns_setServerSet_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dns_setServerSet_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dns_setServerSet_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dns_setServerSet_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dns_setServerSet_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dns_setServerSet_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dns_setServerSet_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dns_setServerSet_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dns_setServerSet_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dns.setServerSet')

    mutation_networkConfig_dns_createSuffixSet_parser = mutation_networkConfig_dns_subparsers.add_parser('createSuffixSet', 
            help='createSuffixSet() dns operation', 
            usage=get_help("mutation_networkConfig_dns_createSuffixSet"))

    mutation_networkConfig_dns_createSuffixSet_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dns_createSuffixSet_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dns_createSuffixSet_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dns_createSuffixSet_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dns_createSuffixSet_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dns_createSuffixSet_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dns_createSuffixSet_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dns_createSuffixSet_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dns_createSuffixSet_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dns_createSuffixSet_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dns_createSuffixSet_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dns_createSuffixSet_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dns_createSuffixSet_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dns_createSuffixSet_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dns_createSuffixSet_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dns.createSuffixSet')

    mutation_networkConfig_dns_updateSuffixSet_parser = mutation_networkConfig_dns_subparsers.add_parser('updateSuffixSet', 
            help='updateSuffixSet() dns operation', 
            usage=get_help("mutation_networkConfig_dns_updateSuffixSet"))

    mutation_networkConfig_dns_updateSuffixSet_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dns_updateSuffixSet_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dns_updateSuffixSet_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dns_updateSuffixSet_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dns_updateSuffixSet_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dns_updateSuffixSet_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dns_updateSuffixSet_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dns_updateSuffixSet_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dns_updateSuffixSet_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dns_updateSuffixSet_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dns_updateSuffixSet_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dns_updateSuffixSet_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dns_updateSuffixSet_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dns_updateSuffixSet_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dns_updateSuffixSet_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dns.updateSuffixSet')

    mutation_networkConfig_dns_deleteSuffixSet_parser = mutation_networkConfig_dns_subparsers.add_parser('deleteSuffixSet', 
            help='deleteSuffixSet() dns operation', 
            usage=get_help("mutation_networkConfig_dns_deleteSuffixSet"))

    mutation_networkConfig_dns_deleteSuffixSet_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dns_deleteSuffixSet_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dns_deleteSuffixSet_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dns_deleteSuffixSet_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dns_deleteSuffixSet_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dns_deleteSuffixSet_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dns_deleteSuffixSet_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dns_deleteSuffixSet_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dns_deleteSuffixSet_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dns_deleteSuffixSet_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dns_deleteSuffixSet_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dns_deleteSuffixSet_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dns_deleteSuffixSet_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dns_deleteSuffixSet_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dns_deleteSuffixSet_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dns.deleteSuffixSet')

    mutation_networkConfig_dns_setSuffixSet_parser = mutation_networkConfig_dns_subparsers.add_parser('setSuffixSet', 
            help='setSuffixSet() dns operation', 
            usage=get_help("mutation_networkConfig_dns_setSuffixSet"))

    mutation_networkConfig_dns_setSuffixSet_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_dns_setSuffixSet_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_dns_setSuffixSet_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_dns_setSuffixSet_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_dns_setSuffixSet_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_dns_setSuffixSet_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_dns_setSuffixSet_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_dns_setSuffixSet_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_dns_setSuffixSet_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_dns_setSuffixSet_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_dns_setSuffixSet_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_dns_setSuffixSet_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_dns_setSuffixSet_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_dns_setSuffixSet_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_dns_setSuffixSet_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.dns.setSuffixSet')

    mutation_networkConfig_snmp_parser = mutation_networkConfig_subparsers.add_parser('snmp', 
            help='snmp() networkConfig operation', 
            usage=get_help("mutation_networkConfig_snmp"))

    def _show_mutation_networkConfig_snmp_help(args, configuration=None):
        """Show help when mutation_networkConfig_snmp is called without subcommand"""
        print("\ncatocli mutation networkConfig snmp <subcommand> [options]")
        print("\nAvailable subcommands:")
        print("  createProfile                  createProfile operation\n  createProfileList              createProfileList operation\n  updateProfile                  updateProfile operation\n  updateProfileList              updateProfileList operation\n  deleteProfile                  deleteProfile operation\n  deleteProfileList              deleteProfileList operation\n  setProfileList                 setProfileList operation\n  updateSiteSettings             updateSiteSettings operation\n  updateSiteSettingsList         updateSiteSettingsList operation\n  removeSiteSettings             removeSiteSettings operation\n  ... and 2 more")
        print("\nFor help on a specific subcommand:")
        print("  catocli mutation networkConfig snmp <subcommand> -h")
        return None

    mutation_networkConfig_snmp_subparsers = mutation_networkConfig_snmp_parser.add_subparsers()
    mutation_networkConfig_snmp_parser.set_defaults(func=_show_mutation_networkConfig_snmp_help)

    mutation_networkConfig_snmp_createProfile_parser = mutation_networkConfig_snmp_subparsers.add_parser('createProfile', 
            help='createProfile() snmp operation', 
            usage=get_help("mutation_networkConfig_snmp_createProfile"))

    mutation_networkConfig_snmp_createProfile_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_snmp_createProfile_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_snmp_createProfile_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_snmp_createProfile_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_snmp_createProfile_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_snmp_createProfile_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_snmp_createProfile_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_snmp_createProfile_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_snmp_createProfile_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_snmp_createProfile_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_snmp_createProfile_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_snmp_createProfile_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_snmp_createProfile_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_snmp_createProfile_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_snmp_createProfile_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.snmp.createProfile')

    mutation_networkConfig_snmp_createProfileList_parser = mutation_networkConfig_snmp_subparsers.add_parser('createProfileList', 
            help='createProfileList() snmp operation', 
            usage=get_help("mutation_networkConfig_snmp_createProfileList"))

    mutation_networkConfig_snmp_createProfileList_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_snmp_createProfileList_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_snmp_createProfileList_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_snmp_createProfileList_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_snmp_createProfileList_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_snmp_createProfileList_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_snmp_createProfileList_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_snmp_createProfileList_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_snmp_createProfileList_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_snmp_createProfileList_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_snmp_createProfileList_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_snmp_createProfileList_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_snmp_createProfileList_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_snmp_createProfileList_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_snmp_createProfileList_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.snmp.createProfileList')

    mutation_networkConfig_snmp_updateProfile_parser = mutation_networkConfig_snmp_subparsers.add_parser('updateProfile', 
            help='updateProfile() snmp operation', 
            usage=get_help("mutation_networkConfig_snmp_updateProfile"))

    mutation_networkConfig_snmp_updateProfile_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_snmp_updateProfile_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_snmp_updateProfile_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_snmp_updateProfile_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_snmp_updateProfile_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_snmp_updateProfile_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_snmp_updateProfile_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_snmp_updateProfile_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_snmp_updateProfile_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_snmp_updateProfile_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_snmp_updateProfile_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_snmp_updateProfile_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_snmp_updateProfile_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_snmp_updateProfile_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_snmp_updateProfile_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.snmp.updateProfile')

    mutation_networkConfig_snmp_updateProfileList_parser = mutation_networkConfig_snmp_subparsers.add_parser('updateProfileList', 
            help='updateProfileList() snmp operation', 
            usage=get_help("mutation_networkConfig_snmp_updateProfileList"))

    mutation_networkConfig_snmp_updateProfileList_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_snmp_updateProfileList_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_snmp_updateProfileList_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_snmp_updateProfileList_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_snmp_updateProfileList_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_snmp_updateProfileList_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_snmp_updateProfileList_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_snmp_updateProfileList_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_snmp_updateProfileList_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_snmp_updateProfileList_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_snmp_updateProfileList_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_snmp_updateProfileList_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_snmp_updateProfileList_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_snmp_updateProfileList_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_snmp_updateProfileList_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.snmp.updateProfileList')

    mutation_networkConfig_snmp_deleteProfile_parser = mutation_networkConfig_snmp_subparsers.add_parser('deleteProfile', 
            help='deleteProfile() snmp operation', 
            usage=get_help("mutation_networkConfig_snmp_deleteProfile"))

    mutation_networkConfig_snmp_deleteProfile_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_snmp_deleteProfile_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_snmp_deleteProfile_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_snmp_deleteProfile_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_snmp_deleteProfile_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_snmp_deleteProfile_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_snmp_deleteProfile_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_snmp_deleteProfile_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_snmp_deleteProfile_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_snmp_deleteProfile_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_snmp_deleteProfile_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_snmp_deleteProfile_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_snmp_deleteProfile_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_snmp_deleteProfile_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_snmp_deleteProfile_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.snmp.deleteProfile')

    mutation_networkConfig_snmp_deleteProfileList_parser = mutation_networkConfig_snmp_subparsers.add_parser('deleteProfileList', 
            help='deleteProfileList() snmp operation', 
            usage=get_help("mutation_networkConfig_snmp_deleteProfileList"))

    mutation_networkConfig_snmp_deleteProfileList_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_snmp_deleteProfileList_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_snmp_deleteProfileList_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_snmp_deleteProfileList_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_snmp_deleteProfileList_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_snmp_deleteProfileList_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_snmp_deleteProfileList_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_snmp_deleteProfileList_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_snmp_deleteProfileList_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_snmp_deleteProfileList_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_snmp_deleteProfileList_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_snmp_deleteProfileList_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_snmp_deleteProfileList_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_snmp_deleteProfileList_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_snmp_deleteProfileList_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.snmp.deleteProfileList')

    mutation_networkConfig_snmp_setProfileList_parser = mutation_networkConfig_snmp_subparsers.add_parser('setProfileList', 
            help='setProfileList() snmp operation', 
            usage=get_help("mutation_networkConfig_snmp_setProfileList"))

    mutation_networkConfig_snmp_setProfileList_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_snmp_setProfileList_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_snmp_setProfileList_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_snmp_setProfileList_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_snmp_setProfileList_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_snmp_setProfileList_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_snmp_setProfileList_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_snmp_setProfileList_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_snmp_setProfileList_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_snmp_setProfileList_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_snmp_setProfileList_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_snmp_setProfileList_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_snmp_setProfileList_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_snmp_setProfileList_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_snmp_setProfileList_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.snmp.setProfileList')

    mutation_networkConfig_snmp_updateSiteSettings_parser = mutation_networkConfig_snmp_subparsers.add_parser('updateSiteSettings', 
            help='updateSiteSettings() snmp operation', 
            usage=get_help("mutation_networkConfig_snmp_updateSiteSettings"))

    mutation_networkConfig_snmp_updateSiteSettings_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_snmp_updateSiteSettings_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_snmp_updateSiteSettings_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_snmp_updateSiteSettings_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_snmp_updateSiteSettings_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_snmp_updateSiteSettings_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_snmp_updateSiteSettings_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_snmp_updateSiteSettings_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_snmp_updateSiteSettings_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_snmp_updateSiteSettings_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_snmp_updateSiteSettings_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_snmp_updateSiteSettings_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_snmp_updateSiteSettings_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_snmp_updateSiteSettings_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_snmp_updateSiteSettings_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.snmp.updateSiteSettings')

    mutation_networkConfig_snmp_updateSiteSettingsList_parser = mutation_networkConfig_snmp_subparsers.add_parser('updateSiteSettingsList', 
            help='updateSiteSettingsList() snmp operation', 
            usage=get_help("mutation_networkConfig_snmp_updateSiteSettingsList"))

    mutation_networkConfig_snmp_updateSiteSettingsList_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_snmp_updateSiteSettingsList_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_snmp_updateSiteSettingsList_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_snmp_updateSiteSettingsList_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_snmp_updateSiteSettingsList_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_snmp_updateSiteSettingsList_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_snmp_updateSiteSettingsList_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_snmp_updateSiteSettingsList_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_snmp_updateSiteSettingsList_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_snmp_updateSiteSettingsList_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_snmp_updateSiteSettingsList_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_snmp_updateSiteSettingsList_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_snmp_updateSiteSettingsList_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_snmp_updateSiteSettingsList_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_snmp_updateSiteSettingsList_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.snmp.updateSiteSettingsList')

    mutation_networkConfig_snmp_removeSiteSettings_parser = mutation_networkConfig_snmp_subparsers.add_parser('removeSiteSettings', 
            help='removeSiteSettings() snmp operation', 
            usage=get_help("mutation_networkConfig_snmp_removeSiteSettings"))

    mutation_networkConfig_snmp_removeSiteSettings_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_snmp_removeSiteSettings_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_snmp_removeSiteSettings_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_snmp_removeSiteSettings_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_snmp_removeSiteSettings_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_snmp_removeSiteSettings_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_snmp_removeSiteSettings_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_snmp_removeSiteSettings_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_snmp_removeSiteSettings_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_snmp_removeSiteSettings_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_snmp_removeSiteSettings_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_snmp_removeSiteSettings_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_snmp_removeSiteSettings_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_snmp_removeSiteSettings_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_snmp_removeSiteSettings_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.snmp.removeSiteSettings')

    mutation_networkConfig_snmp_removeSiteSettingsList_parser = mutation_networkConfig_snmp_subparsers.add_parser('removeSiteSettingsList', 
            help='removeSiteSettingsList() snmp operation', 
            usage=get_help("mutation_networkConfig_snmp_removeSiteSettingsList"))

    mutation_networkConfig_snmp_removeSiteSettingsList_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_snmp_removeSiteSettingsList_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_snmp_removeSiteSettingsList_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_snmp_removeSiteSettingsList_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_snmp_removeSiteSettingsList_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_snmp_removeSiteSettingsList_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_snmp_removeSiteSettingsList_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_snmp_removeSiteSettingsList_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_snmp_removeSiteSettingsList_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_snmp_removeSiteSettingsList_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_snmp_removeSiteSettingsList_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_snmp_removeSiteSettingsList_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_snmp_removeSiteSettingsList_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_snmp_removeSiteSettingsList_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_snmp_removeSiteSettingsList_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.snmp.removeSiteSettingsList')

    mutation_networkConfig_snmp_setSiteSettingsList_parser = mutation_networkConfig_snmp_subparsers.add_parser('setSiteSettingsList', 
            help='setSiteSettingsList() snmp operation', 
            usage=get_help("mutation_networkConfig_snmp_setSiteSettingsList"))

    mutation_networkConfig_snmp_setSiteSettingsList_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_snmp_setSiteSettingsList_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_snmp_setSiteSettingsList_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_snmp_setSiteSettingsList_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_snmp_setSiteSettingsList_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_snmp_setSiteSettingsList_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_snmp_setSiteSettingsList_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_snmp_setSiteSettingsList_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_snmp_setSiteSettingsList_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_snmp_setSiteSettingsList_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_snmp_setSiteSettingsList_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_snmp_setSiteSettingsList_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_snmp_setSiteSettingsList_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_snmp_setSiteSettingsList_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_snmp_setSiteSettingsList_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.snmp.setSiteSettingsList')

    mutation_networkConfig_bandwidthManagement_parser = mutation_networkConfig_subparsers.add_parser('bandwidthManagement', 
            help='bandwidthManagement() networkConfig operation', 
            usage=get_help("mutation_networkConfig_bandwidthManagement"))

    def _show_mutation_networkConfig_bandwidthManagement_help(args, configuration=None):
        """Show help when mutation_networkConfig_bandwidthManagement is called without subcommand"""
        print("\ncatocli mutation networkConfig bandwidthManagement <subcommand> [options]")
        print("\nAvailable subcommands:")
        print("  createPriority                 createPriority operation\n  updatePriority                 updatePriority operation\n  deletePriority                 deletePriority operation\n  updateSiteSettings             updateSiteSettings operation\n  removeSiteOverride             removeSiteOverride operation")
        print("\nFor help on a specific subcommand:")
        print("  catocli mutation networkConfig bandwidthManagement <subcommand> -h")
        return None

    mutation_networkConfig_bandwidthManagement_subparsers = mutation_networkConfig_bandwidthManagement_parser.add_subparsers()
    mutation_networkConfig_bandwidthManagement_parser.set_defaults(func=_show_mutation_networkConfig_bandwidthManagement_help)

    mutation_networkConfig_bandwidthManagement_createPriority_parser = mutation_networkConfig_bandwidthManagement_subparsers.add_parser('createPriority', 
            help='createPriority() bandwidthManagement operation', 
            usage=get_help("mutation_networkConfig_bandwidthManagement_createPriority"))

    mutation_networkConfig_bandwidthManagement_createPriority_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_bandwidthManagement_createPriority_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_bandwidthManagement_createPriority_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_bandwidthManagement_createPriority_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_bandwidthManagement_createPriority_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_bandwidthManagement_createPriority_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_bandwidthManagement_createPriority_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_bandwidthManagement_createPriority_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_bandwidthManagement_createPriority_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_bandwidthManagement_createPriority_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_bandwidthManagement_createPriority_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_bandwidthManagement_createPriority_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_bandwidthManagement_createPriority_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_bandwidthManagement_createPriority_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_bandwidthManagement_createPriority_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.bandwidthManagement.createPriority')

    mutation_networkConfig_bandwidthManagement_updatePriority_parser = mutation_networkConfig_bandwidthManagement_subparsers.add_parser('updatePriority', 
            help='updatePriority() bandwidthManagement operation', 
            usage=get_help("mutation_networkConfig_bandwidthManagement_updatePriority"))

    mutation_networkConfig_bandwidthManagement_updatePriority_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_bandwidthManagement_updatePriority_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_bandwidthManagement_updatePriority_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_bandwidthManagement_updatePriority_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_bandwidthManagement_updatePriority_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_bandwidthManagement_updatePriority_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_bandwidthManagement_updatePriority_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_bandwidthManagement_updatePriority_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_bandwidthManagement_updatePriority_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_bandwidthManagement_updatePriority_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_bandwidthManagement_updatePriority_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_bandwidthManagement_updatePriority_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_bandwidthManagement_updatePriority_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_bandwidthManagement_updatePriority_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_bandwidthManagement_updatePriority_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.bandwidthManagement.updatePriority')

    mutation_networkConfig_bandwidthManagement_deletePriority_parser = mutation_networkConfig_bandwidthManagement_subparsers.add_parser('deletePriority', 
            help='deletePriority() bandwidthManagement operation', 
            usage=get_help("mutation_networkConfig_bandwidthManagement_deletePriority"))

    mutation_networkConfig_bandwidthManagement_deletePriority_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_bandwidthManagement_deletePriority_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_bandwidthManagement_deletePriority_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_bandwidthManagement_deletePriority_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_bandwidthManagement_deletePriority_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_bandwidthManagement_deletePriority_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_bandwidthManagement_deletePriority_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_bandwidthManagement_deletePriority_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_bandwidthManagement_deletePriority_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_bandwidthManagement_deletePriority_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_bandwidthManagement_deletePriority_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_bandwidthManagement_deletePriority_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_bandwidthManagement_deletePriority_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_bandwidthManagement_deletePriority_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_bandwidthManagement_deletePriority_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.bandwidthManagement.deletePriority')

    mutation_networkConfig_bandwidthManagement_updateSiteSettings_parser = mutation_networkConfig_bandwidthManagement_subparsers.add_parser('updateSiteSettings', 
            help='updateSiteSettings() bandwidthManagement operation', 
            usage=get_help("mutation_networkConfig_bandwidthManagement_updateSiteSettings"))

    mutation_networkConfig_bandwidthManagement_updateSiteSettings_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_bandwidthManagement_updateSiteSettings_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_bandwidthManagement_updateSiteSettings_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_bandwidthManagement_updateSiteSettings_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_bandwidthManagement_updateSiteSettings_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_bandwidthManagement_updateSiteSettings_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_bandwidthManagement_updateSiteSettings_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_bandwidthManagement_updateSiteSettings_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_bandwidthManagement_updateSiteSettings_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_bandwidthManagement_updateSiteSettings_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_bandwidthManagement_updateSiteSettings_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_bandwidthManagement_updateSiteSettings_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_bandwidthManagement_updateSiteSettings_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_bandwidthManagement_updateSiteSettings_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_bandwidthManagement_updateSiteSettings_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.bandwidthManagement.updateSiteSettings')

    mutation_networkConfig_bandwidthManagement_removeSiteOverride_parser = mutation_networkConfig_bandwidthManagement_subparsers.add_parser('removeSiteOverride', 
            help='removeSiteOverride() bandwidthManagement operation', 
            usage=get_help("mutation_networkConfig_bandwidthManagement_removeSiteOverride"))

    mutation_networkConfig_bandwidthManagement_removeSiteOverride_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_bandwidthManagement_removeSiteOverride_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_bandwidthManagement_removeSiteOverride_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_bandwidthManagement_removeSiteOverride_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_bandwidthManagement_removeSiteOverride_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_bandwidthManagement_removeSiteOverride_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_bandwidthManagement_removeSiteOverride_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_bandwidthManagement_removeSiteOverride_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_bandwidthManagement_removeSiteOverride_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_bandwidthManagement_removeSiteOverride_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_bandwidthManagement_removeSiteOverride_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_bandwidthManagement_removeSiteOverride_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_bandwidthManagement_removeSiteOverride_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_bandwidthManagement_removeSiteOverride_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_bandwidthManagement_removeSiteOverride_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.bandwidthManagement.removeSiteOverride')

    mutation_networkConfig_socketWebUi_parser = mutation_networkConfig_subparsers.add_parser('socketWebUi', 
            help='socketWebUi() networkConfig operation', 
            usage=get_help("mutation_networkConfig_socketWebUi"))

    def _show_mutation_networkConfig_socketWebUi_help(args, configuration=None):
        """Show help when mutation_networkConfig_socketWebUi is called without subcommand"""
        print("\ncatocli mutation networkConfig socketWebUi <subcommand> [options]")
        print("\nAvailable subcommands:")
        print("  updatePassword                 updatePassword operation\n  updateLanAccess                updateLanAccess operation")
        print("\nFor help on a specific subcommand:")
        print("  catocli mutation networkConfig socketWebUi <subcommand> -h")
        return None

    mutation_networkConfig_socketWebUi_subparsers = mutation_networkConfig_socketWebUi_parser.add_subparsers()
    mutation_networkConfig_socketWebUi_parser.set_defaults(func=_show_mutation_networkConfig_socketWebUi_help)

    mutation_networkConfig_socketWebUi_updatePassword_parser = mutation_networkConfig_socketWebUi_subparsers.add_parser('updatePassword', 
            help='updatePassword() socketWebUi operation', 
            usage=get_help("mutation_networkConfig_socketWebUi_updatePassword"))

    mutation_networkConfig_socketWebUi_updatePassword_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_socketWebUi_updatePassword_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_socketWebUi_updatePassword_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_socketWebUi_updatePassword_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_socketWebUi_updatePassword_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_socketWebUi_updatePassword_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_socketWebUi_updatePassword_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_socketWebUi_updatePassword_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_socketWebUi_updatePassword_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_socketWebUi_updatePassword_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_socketWebUi_updatePassword_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_socketWebUi_updatePassword_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_socketWebUi_updatePassword_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_socketWebUi_updatePassword_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_socketWebUi_updatePassword_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.socketWebUi.updatePassword')

    mutation_networkConfig_socketWebUi_updateLanAccess_parser = mutation_networkConfig_socketWebUi_subparsers.add_parser('updateLanAccess', 
            help='updateLanAccess() socketWebUi operation', 
            usage=get_help("mutation_networkConfig_socketWebUi_updateLanAccess"))

    mutation_networkConfig_socketWebUi_updateLanAccess_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_networkConfig_socketWebUi_updateLanAccess_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_networkConfig_socketWebUi_updateLanAccess_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_networkConfig_socketWebUi_updateLanAccess_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_networkConfig_socketWebUi_updateLanAccess_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_networkConfig_socketWebUi_updateLanAccess_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_networkConfig_socketWebUi_updateLanAccess_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_networkConfig_socketWebUi_updateLanAccess_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_networkConfig_socketWebUi_updateLanAccess_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_networkConfig_socketWebUi_updateLanAccess_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_networkConfig_socketWebUi_updateLanAccess_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_networkConfig_socketWebUi_updateLanAccess_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_networkConfig_socketWebUi_updateLanAccess_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_networkConfig_socketWebUi_updateLanAccess_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_networkConfig_socketWebUi_updateLanAccess_parser.set_defaults(func=createRequest,operation_name='mutation.networkConfig.socketWebUi.updateLanAccess')
