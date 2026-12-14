import os
import json
import re
import traceback
import sys
import ipaddress
import unicodedata
from contextlib import closing
import csv
import shutil
from datetime import datetime
from graphql_client.api.call_api import ApiClient, CallApi
from graphql_client.api_client import ApiException
from ..customLib import writeDataToFile, makeCall, getAccountID, clean_csv_file
from ....Utils.cliutils import load_cli_settings
from ...utils.export_utils import parse_names_arg, filter_items_by_name, merge_items_into_file
from ...utils.export_utils import format_export_filename_template


def ascii_fold_city(name):
    """The siteAddSocketSite API's city lookup uses the canonical ASCII spelling, but the
    snapshot returns localized/diacritic forms (e.g. "Hyderabad" comes back as "Hyderābād",
    "San Luis Potosi" as "San Luis Potosí"). Normalize to ASCII so the create API accepts
    the city. Returns the name unchanged if it is None/empty or folds to empty."""
    if not name:
        return name
    folded = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode("ascii")
    return folded or name


_CITY_CACHE = {}


def resolve_canonical_city(raw_city, country_code, state_code):
    """Resolve a site's city to the canonical spelling in Cato's bundled location DB -- the
    exact form siteAddSocketSite / updateSiteGeneralDetails accept. The snapshot returns
    localized/diacritic variants that don't always match: 'Hyderabad' is stored ASCII, but
    'San Luis Potosi' is stored accented as 'San Luis Potosí'. Blanket ASCII-folding breaks the
    accented ones, so match on country(+state) with accent-insensitive comparison and return
    the DB's canonical city. Falls back to the raw value if there's no match or the DB is
    unavailable. Uses the same local siteLocation.db that `catocli query siteLocation` reads."""
    if not raw_city:
        return raw_city
    key = (raw_city, country_code, state_code)
    if key in _CITY_CACHE:
        return _CITY_CACHE[key]
    result = raw_city
    try:
        import sqlite3
        db_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'query_siteLocation', 'siteLocation.db'))
        folded = ascii_fold_city(raw_city).strip().lower()
        with closing(sqlite3.connect("file:" + db_path + "?mode=ro", uri=True)) as connection:
            rows = connection.execute("SELECT city, stateCode FROM locations WHERE countryCode=?", (country_code,)).fetchall() if country_code else []
        matches = [(c, sc) for (c, sc) in rows if ascii_fold_city(c or "").strip().lower() == folded]
        if matches:
            # Prefer a state match, but the snapshot's state-code scheme (e.g. IN-TG) can differ
            # from the DB's (IN-40) for the same state, so fall back to any city match in the country.
            exact = [c for (c, sc) in matches if sc == state_code]
            result = exact[0] if exact else matches[0][0]
    except Exception:
        result = raw_city
    _CITY_CACHE[key] = result
    return result


def strip_socket_site_ids(data):
    """Pure transform: remove source-tenant-specific ids from an already-built
    `catocli export socket_sites` JSON payload ({"sites": [...]}), in place,
    and return it - so the result is portable to a different tenant. Ported
    from the reference-architecture repo's scripts/migrate_tenant.py
    (strip_socket_site_ids), which hand-rolled this because socket_sites has
    no native per-type --strip-ids flag until now. Shared by this module's
    own --strip-ids handling (export_socket_site_to_json) AND by `catocli
    export all --strip-ids`'s post-processing pass, so both produce
    byte-identical socket_sites.json output. Strips, per site:
      - the top-level site id
      - license_id / license_bw (meaningless in a different tenant)
      - wan_interfaces[].id, lan_interfaces[].id, network_ranges[].id
      - native_range's id (exported under the key `range_id`, not `id`)
      - wifi_ssids[].id
    Does NOT touch Wi-Fi PSKs (the export emits a "CHANGE_ME" placeholder for
    PSK-mode SSIDs; strip-ids leaves it as-is since it is not an id) or
    anything else - see this function's caller for the full migration-checklist
    context."""
    sites = data.get("sites", [])
    for site in sites:
        site.pop("id", None)
        site.pop("license_id", None)
        site.pop("license_bw", None)

        for wan in site.get("wan_interfaces") or []:
            if isinstance(wan, dict):
                wan.pop("id", None)

        for lan in site.get("lan_interfaces") or []:
            if not isinstance(lan, dict):
                continue
            lan.pop("id", None)
            for nr in lan.get("network_ranges") or []:
                if isinstance(nr, dict):
                    nr.pop("id", None)

        native_range = site.get("native_range")
        if isinstance(native_range, dict):
            native_range.pop("id", None)
            native_range.pop("range_id", None)

        for wifi in site.get("wifi_ssids") or []:
            if isinstance(wifi, dict):
                wifi.pop("id", None)

    return data


def generate_template(args):
    """
    Generate template files from embedded templates directory
    """
    try:
        # Get the directory of this script to locate templates
        script_dir = os.path.dirname(os.path.abspath(__file__))
        
        # Try multiple possible template directory locations
        # 1. Development mode: go up 4 directories
        # 2. Installed package: templates should be in the package root
        possible_template_dirs = [
            os.path.join(script_dir, '..', '..', '..', '..', 'templates'),  # Development
            os.path.join(os.path.dirname(script_dir.split('catocli')[0]), 'catocli', 'templates'),  # Installed package
        ]
        
        templates_dir = None
        for potential_dir in possible_template_dirs:
            normalized_dir = os.path.normpath(potential_dir)
            if os.path.exists(normalized_dir):
                templates_dir = normalized_dir
                break
        
        if templates_dir is None:
            # Fallback: look for templates directory in catocli package
            import catocli
            catocli_root = os.path.dirname(os.path.abspath(catocli.__file__))
            fallback_templates_dir = os.path.join(catocli_root, 'templates')
            if os.path.exists(fallback_templates_dir):
                templates_dir = fallback_templates_dir
            else:
                raise Exception(f"Templates directory not found. Searched locations: {possible_template_dirs} and {fallback_templates_dir}")
        
        # Get the template format from export_format argument (defaults to json)
        template_format = getattr(args, 'export_format', 'json')
        
        # Determine output directory
        output_dir = getattr(args, 'output_directory', None)
        if output_dir is None:
            output_dir = os.getcwd()
        elif not os.path.isabs(output_dir):
            output_dir = os.path.join(os.getcwd(), output_dir)
        
        os.makedirs(output_dir, exist_ok=True)
        
        copied_files = []
        current_dir = os.getcwd()
        
        if template_format == 'csv':
            # Copy main socket_sites.csv template
            main_template = 'socket_sites.csv'
            src_path = os.path.join(templates_dir, main_template)
            dst_path = os.path.join(output_dir, main_template)
            
            if os.path.exists(src_path):
                shutil.copy2(src_path, dst_path)
                copied_files.append(dst_path)
                if hasattr(args, 'verbose') and args.verbose:
                    print(f"Copied template: {src_path} -> {dst_path}")
            else:
                print(f"Warning: Template file not found: {src_path}")
            
            # Copy network_ranges template files from sites_config subdirectory
            sites_config_dir = os.path.join(templates_dir, 'sites_config')
            if os.path.exists(sites_config_dir) and os.path.isdir(sites_config_dir):
                # Create sites_config subdirectory in output
                output_sites_config = os.path.join(output_dir, 'sites_config')
                os.makedirs(output_sites_config, exist_ok=True)
                
                # Copy all network_ranges CSV files
                for filename in os.listdir(sites_config_dir):
                    if filename.endswith('_network_ranges.csv'):
                        src_file = os.path.join(sites_config_dir, filename)
                        dst_file = os.path.join(output_sites_config, filename)
                        shutil.copy2(src_file, dst_file)
                        copied_files.append(dst_file)
                        if hasattr(args, 'verbose') and args.verbose:
                            print(f"Copied template: {src_file} -> {dst_file}")
            else:
                print(f"Warning: sites_config directory not found: {sites_config_dir}")
        
        elif template_format == 'json':
            # Copy JSON template file
            template_file = 'socket_sites.json'
            src_path = os.path.join(templates_dir, template_file)
            dst_path = os.path.join(output_dir, template_file)
            
            if os.path.exists(src_path):
                shutil.copy2(src_path, dst_path)
                copied_files.append(dst_path)
                if hasattr(args, 'verbose') and args.verbose:
                    print(f"Copied template: {src_path} -> {dst_path}")
            else:
                print(f"Warning: Template file not found: {src_path}")
        
        if copied_files:
            print(f"Successfully generated {template_format.upper()} template files:")
            # Display relative paths if files are in current directory, otherwise absolute
            for file_path in copied_files:
                try:
                    rel_path = os.path.relpath(file_path, current_dir)
                    # If relative path doesn't go up directories, use it; otherwise use absolute
                    if not rel_path.startswith('..'):
                        print(f"  {rel_path}")
                    else:
                        print(f"  {file_path}")
                except ValueError:
                    # On Windows, relpath can fail if paths are on different drives
                    print(f"  {file_path}")
            return [{"success": True, "template_format": template_format, "copied_files": copied_files}]
        else:
            return [{"success": False, "error": f"No template files found for format: {template_format}"}]
    
    except Exception as e:
        print(f"Error generating template: {str(e)}")
        return [{"success": False, "error": str(e)}]

def _filter_entity_sites_by_name(entity_sites, args, verbose=False):
    """Apply --names (comma-separated site names, exact/case-insensitive)
    filtering to an entityLookup(type="site") items list, shared by both the
    JSON and CSV socket_sites export paths. Prints a warning for any
    requested name that matched nothing; returns (filtered_or_original_list,
    error_result_or_None) - error_result is set (and the caller should
    return it immediately) only when --names matched NOTHING at all."""
    names = parse_names_arg(getattr(args, 'names', None))
    if not names:
        return entity_sites, None

    wanted_lower = {n.lower() for n in names}
    matched_lower = set()
    filtered = []
    for site_entity in entity_sites:
        site_name = (site_entity.get('entity', {}).get('name') or '').strip()
        if site_name.lower() in wanted_lower:
            matched_lower.add(site_name.lower())
            filtered.append(site_entity)

    not_found = [n for n in names if n.lower() not in matched_lower]
    if not_found:
        print(f"WARNING: --names: no site found for: {', '.join(not_found)}")

    if not filtered:
        return filtered, [{
            "success": False,
            "error": f"--names matched no sites among the requested name(s): {', '.join(names)}",
            "not_found": not_found,
        }]

    if verbose:
        print(f"--names: {len(filtered)} site(s) matched out of {len(names)} requested name(s)")

    return filtered, None


# ---------------------------------------------------------------------------
# Site-type export buckets. The account snapshot's infoSiteSnapshot.connType
# (GraphQL ProtoType enum) is the discriminator:
#   socket_sites        physical sockets (the historical export; the set stays
#                       user-tunable via settings["export_by_socket_type"])
#   vsocket_sites       cloud/vSocket primaries (AWS/Azure/GCP/ESX + legacy
#                       VSOCKET_VGX* values)
#   ipsec_sites         IPSec sites (IKEv2 + legacy host/client)
#   interconnect_sites  Cato Cloud Interconnect (CROSS_CONNECT)
# JSON-only for the non-socket buckets (CSV support may come later).
SITE_EXPORT_BUCKETS = {
    'vsocket_sites': {
        'conn_types': {
            'SOCKET_AWS1500', 'SOCKET_AZ1500', 'SOCKET_GCP1500', 'SOCKET_ESX1500',
            'VSOCKET_VGX', 'VSOCKET_VGX_AWS', 'VSOCKET_VGX_AZURE', 'VSOCKET_VGX_ESX',
        },
        'label': 'vSocket',
    },
    'ipsec_sites': {
        'conn_types': {'IPSEC_V2', 'IPSEC_HOST', 'IPSEC_CLIENT'},
        'label': 'IPSec',
    },
    'interconnect_sites': {
        'conn_types': {'CROSS_CONNECT'},
        'label': 'Cloud Interconnect',
    },
}


def export_socket_sites_dispatcher(args, configuration):
    """
    Dispatcher function that routes to JSON or CSV export based on format argument
    """
    # Check if template generation is requested
    if hasattr(args, 'generate_template') and args.generate_template:
        return generate_template(args)
    
    export_format = getattr(args, 'export_format', 'json')

    if export_format == 'csv':
        if getattr(args, 'merge_into', None):
            return [{"success": False, "error": "--merge-into is only supported with the default JSON format (-f json) for socket_sites - it upserts into a {\"sites\": [...]} JSON file, which has no CSV equivalent"}]
        if getattr(args, 'strip_ids', False):
            print("WARNING: --strip-ids has no effect on -f csv output for socket_sites (it only applies to the JSON {\"sites\": [...]} shape) - ignoring")
        return export_socket_site_to_csv(args, configuration)
    else:
        return export_socket_site_to_json(args, configuration)


def export_socket_site_to_json(args, configuration, bucket=None):
    """
    Export consolidated site and socket data to JSON format
    """
    processed_data = {'sites':[]}
    warning_stats = {
        'missing_sites': 0,
        'missing_interfaces': 0,
        'missing_data': 0,
        'missing_interface_details': []
    }

    try:
        # Load CLI settings using the robust function
        settings = load_cli_settings()
        # Note: load_cli_settings() now returns embedded defaults if file cannot be loaded
        
        account_id = getAccountID(args, configuration)

        # Get siteIDs from args if provided
        site_ids = []
        if hasattr(args, 'siteIDs') and args.siteIDs:
            site_ids = [site_id.strip() for site_id in args.siteIDs.split(',') if site_id.strip()]
        
        if hasattr(args, 'verbose') and args.verbose:
            if site_ids:
                print(f"Found {len(site_ids)} site(s) matching the provided site IDs")
            else:
                print(f"Found {len(site_ids)} site(s) in account")

        if not site_ids:
            site_ids = None

        ###############################################################
        ## Call APIs to retrieve sites, interface and network ranges ##
        ###############################################################
        entity_sites = getEntityLookup(args, configuration, account_id, "site", site_ids, None)
        if not entity_sites or len(entity_sites) == 0:
            if site_ids:
                # User provided specific site IDs but none were found
                print(f"No sites found matching the provided site IDs: {', '.join(site_ids)}")
                print("Please verify the site IDs are correct and that they exist in this account.")
                return [{"success": False, "message": f"No sites found for the specified site IDs: {', '.join(site_ids)}", "sites_requested": site_ids}]
            else:
                # No site filter was provided but no sites exist at all
                print("No sites found in this account.")
                return [{"success": False, "message": "No sites found in account", "account_id": account_id}]

        entity_sites, names_filter_error = _filter_entity_sites_by_name(entity_sites, args, verbose=hasattr(args, 'verbose') and args.verbose)
        if names_filter_error:
            return names_filter_error

        total_sites = len(entity_sites)
        heading = SITE_EXPORT_BUCKETS[bucket]['label'] if bucket else 'physical socket'
        print(f"\nExporting Cato {heading} sites:\n")
        print(f"{total_sites} site(s) found...\n")

        # Get DHCP relay groups mapping once for the entire export
        dhcp_relay_groups = getDhcpRelayGroups(args, configuration, account_id)

        # Fetch accountSnapshot data for ALL sites up front, batched into as
        # few POSTs as possible (see getAccountSnapshotSitesMap), instead of
        # one getAccountSnapshot call per site inside the loop below - that
        # per-site pattern produces a rapid same-IP burst of sequential POSTs
        # that can trip the Cato API edge's WAF rate/bot heuristics.
        all_site_ids = [entity_site["entity"]["id"] for entity_site in entity_sites]
        snapshot_sites_map = getAccountSnapshotSitesMap(args, configuration, account_id, all_site_ids)

        # IPSec sites carry a Cato-side endpoint (publicCatoIp) the site config
        # does not expose; it comes from the account snapshot's info.ipsec and is
        # a PoP-allocated IP. Fetch the allocated-IP map once so each endpoint's
        # catoIP can be recorded by its allocation name/description.
        ipsec_allocated_ip_map = (
            getAllocatedIpsByIp(args, configuration, account_id)
            if bucket == 'ipsec_sites' else {}
        )

        for idx, entity_site in enumerate(entity_sites, 1):
            site_id = entity_site["entity"]["id"]
            entity_input = {"id":site_id,"type":"site"}
            snapshot_site = snapshot_sites_map.get(str(site_id), {})
            entity_network_interfaces = getEntityLookup(args, configuration, account_id, "networkInterface",None, entity_input)
            # Use networkRangeList API for accurate local_ip values
            network_range_items = getNetworkRangeList(args, configuration, account_id, site_id)
            # Also get siteRange entityLookup for interface name mapping (networkRangeList doesn't include interfaceName)
            entity_network_ranges = getEntityLookup(args, configuration, account_id, "siteRange", None, entity_input)

            connectionType = snapshot_site.get('infoSiteSnapshot', {}).get('connType', "")
            site_name = snapshot_site.get('infoSiteSnapshot', {}).get('name', 'Unknown')

            cur_site = {
                'wan_interfaces': [],
                'lan_interfaces': [],
                'native_range': {}
            }

            if bucket is None:
                in_bucket = connectionType in settings["export_by_socket_type"]
                bucket_label = 'physical socket'
            else:
                in_bucket = connectionType in SITE_EXPORT_BUCKETS[bucket]['conn_types']
                bucket_label = SITE_EXPORT_BUCKETS[bucket]['label']
            if not in_bucket:
                print(f"[{idx}/{total_sites}] Skipping site outside this export's type bucket: {site_name} (ID: {site_id}, connType: {connectionType})")
            else:
                print(f"[{idx}/{total_sites}] Processing {bucket_label} site: {site_name} (ID: {site_id})")
                cur_site['id'] = site_id
                cur_site['name'] = snapshot_site.get('infoSiteSnapshot', {}).get('name')
                cur_site['description'] = snapshot_site.get('infoSiteSnapshot', {}).get('description')
                cur_site['connection_type'] = connectionType
                cur_site['type'] = snapshot_site.get('infoSiteSnapshot', {}).get('type')
                if bucket == 'ipsec_sites':
                    # Record the primary/secondary publicCatoIp (by allocated-IP
                    # name/description) + destination_type from the snapshot, so
                    # cato_ipsec_site can satisfy the IPv4 publicCatoIp requirement.
                    cur_site['ipsec'] = buildIpsecEndpoints(snapshot_site, ipsec_allocated_ip_map)
                if bucket == 'interconnect_sites':
                    # Cloud Interconnect sites carry one physical connection per
                    # HA role (PRIMARY/SECONDARY) that the site config / snapshot
                    # does not expose - fetch each role's connection id, then its
                    # full config, so the export is faithful/re-importable and a
                    # purge can delete connections before the site (removeSite
                    # otherwise fails with "You must delete the connections
                    # before deleting the site.").
                    cur_site['connections'] = getCloudInterconnectConnections(args, configuration, account_id, site_id)
                cur_site['license_id'] = None
                cur_site['license_bw'] = None
                cur_site['wifi_ssids'] = getWifiSsidList(args, configuration, account_id, site_id)
                cur_site = populateSiteLocationData(args, configuration, account_id, site_id, snapshot_site, cur_site)

                # Create a map of interfaces from account snapshot for native range lookup
                site_interfaces = snapshot_site.get('infoSiteSnapshot', {}).get('interfaces', [])
                interface_lookup = {}  # Map interface ID to interface data

                # Build precedence map from devices.interfaces.naturalOrder
                # naturalOrder: 1 = ACTIVE, 2 = PASSIVE, 3 = LAST_RESORT
                precedence_map = {}  # Map interface ID to precedence string
                site_devices = snapshot_site.get('devices') or []
                for device in site_devices:
                    device_interfaces = device.get('interfaces', [])
                    for device_iface in device_interfaces:
                        iface_id = device_iface.get('id')
                        natural_order = device_iface.get('naturalOrder')
                        if iface_id and natural_order:
                            if natural_order == 1:
                                precedence_map[iface_id] = "ACTIVE"
                            elif natural_order == 2:
                                precedence_map[iface_id] = "PASSIVE"
                            elif natural_order == 3:
                                precedence_map[iface_id] = "LAST_RESORT"

                if hasattr(args, 'verbose') and args.verbose:
                    print(f"DEBUG: Processing site {site_id} ({cur_site['name']}) with {len(site_interfaces)} interfaces")
                    print(f"DEBUG: Built precedence map with {len(precedence_map)} entries: {precedence_map}")

                for interface in site_interfaces:
                    role = interface.get('wanRoleInterfaceInfo', "")
                    dest_type = interface.get('destType', "")
                    interfaceName = interface.get('id', "")
                    
                    # Store interface data for lookup
                    interface_lookup[interfaceName] = {
                        'dest_type': dest_type,
                        'name': interface.get('name', ""),
                        'role': role
                    }
                    
                    # Process WAN interfaces
                    if role is not None and role[0:3] == "wan":
                        cur_wan_interface = {}
                        if interfaceName[0:3] in ("WAN", "USB", "LTE"):
                            cur_wan_interface['id'] = site_id+":"+ interface.get('id', "")
                        else:
                            cur_wan_interface['id'] = site_id+":INT_"+ interface.get('id', "")
                        # Format WAN interface index: INT_X for numeric values, keep as-is for non-numeric
                        wan_interface_id = interface.get('id', "")
                        if isinstance(wan_interface_id, (int, str)) and str(wan_interface_id).isdigit():
                            cur_wan_interface['index'] = f"INT_{wan_interface_id}"
                        else:
                            cur_wan_interface['index'] = wan_interface_id
                        cur_wan_interface['name'] = interface.get('name', "")
                        cur_wan_interface['upstream_bandwidth'] = interface.get('upstreamBandwidth', 0)
                        cur_wan_interface['downstream_bandwidth'] = interface.get('downstreamBandwidth', 0)
                        cur_wan_interface['dest_type'] = dest_type
                        cur_wan_interface['role'] = role
                        # Get precedence from naturalOrder mapping, default to ACTIVE if not found
                        cur_wan_interface['precedence'] = precedence_map.get(wan_interface_id, "ACTIVE")
                        cur_site['wan_interfaces'].append(cur_wan_interface)
                    
                    # Process LAN_LAG_MEMBER interfaces
                    elif dest_type == "LAN_LAG_MEMBER":
                        if hasattr(args, 'verbose') and args.verbose:            
                            print(f"DEBUG: Processing LAN_LAG_MEMBER interface for site {site_id}: {interface.get('name', '')} (id: {interface.get('id', '')})")
                        cur_lan_interface = {
                            'network_ranges': []
                        }
                        # LAN_LAG_MEMBER interfaces don't have a numeric ID, only index and name
                        cur_lan_interface['id'] = ''  # No ID for LAN_LAG_MEMBER
                        cur_lan_interface['name'] = interface.get('name', "")
                        # Format interface index: INT_X for numeric values, keep as-is for non-numeric
                        interface_id = interface.get('id', "")
                        if isinstance(interface_id, (int, str)) and str(interface_id).isdigit():
                            cur_lan_interface['index'] = f"INT_{interface_id}"
                        else:
                            cur_lan_interface['index'] = interface_id
                        cur_lan_interface['dest_type'] = dest_type
                        cur_site['lan_interfaces'].append(cur_lan_interface)
                        if hasattr(args, 'verbose') and args.verbose:
                            print(f"DEBUG: Added LAN_LAG_MEMBER interface: {cur_lan_interface}")
                
                # Store the interface lookup for later use
                cur_site['_interface_lookup'] = interface_lookup

                # Non-interface site types (IPSec, interconnect) carry no
                # socket interfaces, so the interface-driven native_range
                # extraction above leaves it empty -- but the siteRange
                # entityLookup still returns the native range. Fill subnet
                # (the only field cato_ipsec_site needs) from there.
                if not cur_site.get('native_range') and entity_network_ranges:
                    for nr in entity_network_ranges:
                        nr_name = nr.get('entity', {}).get('name', '') or ''
                        if nr_name.endswith('Native Range'):
                            nr_helper = nr.get('helperFields', {}) or {}
                            if nr_helper.get('subnet'):
                                cur_site['native_range'] = {
                                    'subnet': nr_helper.get('subnet'),
                                    'range_name': 'Native Range',
                                }
                            break

                if site_id:
                    processed_data['sites'].append(cur_site)
                    if hasattr(args, 'verbose') and args.verbose:        
                        print(f"DEBUG: Added site {site_id} ({cur_site['name']}) with {len(cur_site['lan_interfaces'])} LAN interfaces")

            ##################################################################################
            ## Process entity lookup LAN network interfaces adding to site object by site_id##
            ##################################################################################
            for lan_ni in entity_network_interfaces:
                # Only add interface if the site exists in processed_data
                lan_ni_helper_fields = lan_ni.get("helperFields", {})
                lan_ni_entity_data = lan_ni.get('entity', {})
                lan_ni_site_id = str(lan_ni_helper_fields.get('siteId', ""))
                cur_site_entry = next((site for site in processed_data['sites'] if site['id'] == lan_ni_site_id), None)
                if cur_site_entry:
                    cur_lan_interface = {'network_ranges': []}
                    ni_interface_id = lan_ni_entity_data.get('id', "")
                    ni_interface_name = lan_ni_helper_fields.get('interfaceName', "")
                    lan_ni_subnet = str(lan_ni_helper_fields.get('subnet', ""))
                    ni_index = lan_ni_helper_fields.get('interfaceId', "")
                    ni_index = f"INT_{ni_index}" if isinstance(ni_index, (int, str)) and str(ni_index).isdigit() else ni_index
                    # Use isDefault flag from API instead of hardcoded map
                    is_default_interface = lan_ni_helper_fields.get('isDefault', False)

                    # Skip WiFi radio network interfaces (e.g. WBR1) - they're
                    # owned by cato_wifi_ssid (see cur_site_entry['wifi_ssids']),
                    # not a separate cato_lan_interface. Double-managing them
                    # would create a conflicting lan_interface + network_ranges
                    # for the same subnet the SSID already represents.
                    wifi_interface_ids = {
                        str(w.get('network_interface_id'))
                        for w in cur_site_entry.get('wifi_ssids', [])
                        if w.get('network_interface_id')
                    }
                    if not is_default_interface and _is_wifi_radio_interface(ni_index, ni_interface_id, wifi_interface_ids):
                        if hasattr(args, 'verbose') and args.verbose:
                            print(f"DEBUG: Skipping WiFi radio interface '{ni_interface_name}' (index: {ni_index}) on site {cur_site_entry.get('name', lan_ni_site_id)} - owned by cato_wifi_ssid")
                        continue

                    if is_default_interface:
                        cur_site_entry["native_range"]["interface_id"] = ni_interface_id
                        cur_site_entry["native_range"]["interface_name"] = ni_interface_name
                        cur_site_entry["native_range"]["subnet"] = lan_ni_subnet
                        cur_site_entry["native_range"]["index"] = ni_index
                        
                        # Get interface details from the stored lookup data
                        interface_lookup = cur_site_entry.get('_interface_lookup', {})
                        interface_details = interface_lookup.get(str(lan_ni_helper_fields.get('interfaceId', '')), {})
                        native_range_dest_type = interface_details.get('dest_type', '')
                        cur_site_entry["native_range"]["dest_type"] = native_range_dest_type
                        
                        # Set lag_min_links to 1 for LAN_LAG_MASTER interfaces (API doesn't return this value)
                        lag_min_links = None
                        if 'LAN_LAG_MASTER' in native_range_dest_type:
                            lag_min_links = '1'
                        cur_site_entry["native_range"]["lag_min_links"] = lag_min_links
                        
                        cur_site_entry['lan_interfaces'].append({"network_ranges": [],"default_lan":True})
                    else:
                        cur_lan_interface['id'] = ni_interface_id
                        cur_lan_interface['name'] = ni_interface_name
                        cur_lan_interface['index'] = ni_index
                        cur_lan_interface['dest_type'] = lan_ni_helper_fields.get('destType', "")
                        # temporarily add subnet to interface to be used later to flag native range_range
                        cur_lan_interface['subnet'] = lan_ni_subnet
                        cur_site_entry['lan_interfaces'].append(cur_lan_interface)
                else:
                    if hasattr(args, 'verbose') and args.verbose:
                        ni_interface_name = lan_ni_helper_fields.get('interfaceName', "")
                        ni_interface_id = lan_ni_entity_data.get('id', "")
                        print(f"WARNING: Site {lan_ni_site_id} not found in snapshot data, skipping interface {ni_interface_name} ({ni_interface_id})")

            #############################################################################
            ## Process network ranges using both APIs:                             ##
            ## - networkRangeList for accurate local_ip, gateway, dhcp data        ##
            ## - siteRange entityLookup for interfaceName mapping                  ##
            #############################################################################
            # Build range_id to interface_name mapping from siteRange entityLookup
            range_to_interface = {}
            for range_entity in entity_network_ranges:
                entity_id = range_entity.get('entity', {}).get('id', '')
                helper_fields = range_entity.get("helperFields", {})
                interface_name = helper_fields.get('interfaceName', '')
                if entity_id and interface_name:
                    range_to_interface[entity_id] = interface_name

            # Get site entry for this site
            nr_site_entry = next((site for site in processed_data['sites'] if site['id'] == site_id), None)
            if nr_site_entry:
                site_native_range = nr_site_entry.get('native_range', {})

                for nr_item in network_range_items:
                    if hasattr(args, 'verbose') and args.verbose:
                        print(f"Processing network range: {nr_item}")

                    # Extract fields from networkRangeList API response
                    range_id = nr_item.get('networkRangeId', "")
                    range_name = nr_item.get('name', "")
                    if range_name and " \\ " in range_name:
                        range_name = range_name.split(" \\ ").pop()

                    nr_subnet = nr_item.get('subnet', None)
                    # A single-host routed range (e.g. a route-server peer) is returned as a bare IP;
                    # the provider requires CIDR, so normalize "x.x.x.x" -> "x.x.x.x/32".
                    if nr_subnet and "/" not in nr_subnet:
                        nr_subnet = nr_subnet + "/32"
                    nr_vlan = nr_item.get('vlan', None)
                    nr_mdns_reflector = nr_item.get('mdnsReflector', False)
                    nr_internet_only = nr_item.get('internetOnly', False)
                    nr_translated_subnet = nr_item.get('translatedSubnet', None)
                    # A translated subnet equal to the real subnet is identity NAT (no translation).
                    # The read API returns the subnet itself as translatedSubnet for no-NAT ranges, but
                    # re-sending it on create fails "Real IP range and translated IP range must have the
                    # exact same subnet size" when the API compares it against a differently-sized range
                    # (e.g. a /24 VLAN interface vs the /23 native range), and is a rejected no-op on
                    # tenants without Static Range Translation. Null identity translations so the provider
                    # omits translatedSubnet entirely for no-NAT ranges. Mirrors the guard in 1-configs.tf.
                    if nr_translated_subnet:
                        _nr_t_norm = nr_translated_subnet if "/" in nr_translated_subnet else nr_translated_subnet + "/32"
                        if _nr_t_norm == nr_subnet:
                            nr_translated_subnet = None

                    # Non-native ranges use their OWN localIp (null for routed ranges).
                    nr_local_ip = nr_item.get('localIp')
                    # Native range ONLY: when localIp is null (HA/cloud) the socket's IP is exposed
                    # as a management / Azure floating IP. Mirrors the provider (localIp ?? primaryManagementIp).
                    # Must NOT be applied to non-native ranges -- it would place the native IP outside
                    # their subnet ("Local IP X is not within the Network Range").
                    nr_native_local_ip = nr_local_ip or nr_item.get('primaryManagementIp') or nr_item.get('secondaryManagementIp') or nr_item.get('azureFloatingIp')
                    nr_gateway = nr_item.get('gateway', None)
                    # "254.254.254.254" is the API's sentinel for an Automatic gateway; emit null so the
                    # provider omits it and the API auto-assigns (sending it fails "Gateway must be within Native Range").
                    if nr_gateway == "254.254.254.254":
                        nr_gateway = None

                    # Map rangeType from API to export format
                    api_range_type = nr_item.get('rangeType', "")
                    if api_range_type == "Routed":
                        nr_range_type = "Routed"
                    elif api_range_type == "Direct":
                        nr_range_type = "Direct"
                    elif api_range_type in ("Native", "SecondaryNative"):
                        nr_range_type = api_range_type  # pass native range types through (not VLAN)
                    else:  # "VLAN" / unknown
                        nr_range_type = "VLAN"

                    # DHCP settings from nested object
                    dhcp_settings = nr_item.get('dhcpSettings', {}) or {}
                    nr_dhcp_type = dhcp_settings.get('dhcpType', None)
                    nr_ip_range = dhcp_settings.get('ipRange', None)
                    # Treat "0.0.0.0" as null/empty
                    if nr_ip_range == "0.0.0.0":
                        nr_ip_range = None
                    nr_relay_group_id = dhcp_settings.get('relayGroupId', None)
                    nr_dhcp_microsegmentation = dhcp_settings.get('dhcpMicrosegmentation', False)

                    # Map relay group ID to name using the lookup
                    nr_relay_group_name = dhcp_relay_groups.get(nr_relay_group_id) if nr_relay_group_id else None

                    # For Routed/Direct, dhcp_type and vlan are not allowed by the provider
                    if nr_range_type in ("Routed", "Direct"):
                        nr_dhcp_type = None
                        nr_vlan = None

                    # Get interface name from the range_to_interface mapping (from siteRange entityLookup)
                    nr_interface_name = range_to_interface.get(range_id, "")

                    # The site's native range is identified by its API type/name (+ matching
                    # subnet), NOT by an interface-name match -- the native_range base often has
                    # no interface_name, so an interface match would miss it and local_ip is lost.
                    is_native_range = (api_range_type == "Native" or range_name == "Native Range") and (not site_native_range.get("subnet") or nr_subnet == site_native_range["subnet"])

                    if is_native_range:
                        # Native range - populate the site_native_range object
                        site_native_range['subnet'] = nr_subnet
                        site_native_range['range_name'] = range_name
                        site_native_range['range_id'] = range_id
                        site_native_range['vlan'] = nr_vlan
                        site_native_range['mdns_reflector'] = nr_mdns_reflector
                        site_native_range['gateway'] = nr_gateway
                        site_native_range['range_type'] = nr_range_type
                        site_native_range['translated_subnet'] = nr_translated_subnet
                        site_native_range['internet_only'] = nr_internet_only
                        site_native_range['local_ip'] = nr_native_local_ip
                        site_native_range['dhcp_settings'] = {
                            'dhcp_type': nr_dhcp_type,
                            'ip_range': nr_ip_range,
                            'relay_group_id': None,
                            'relay_group_name': nr_relay_group_name,
                            'dhcp_microsegmentation': nr_dhcp_microsegmentation if nr_dhcp_microsegmentation else None
                        }
                    elif site_native_range.get("interface_name", "") == nr_interface_name:
                        # Non-native range on the default interface
                        nr_lan_interface_entry = next((lan_nic for lan_nic in nr_site_entry["lan_interfaces"] if 'default_lan' in lan_nic and lan_nic['default_lan']), None)
                        if nr_lan_interface_entry:
                            cur_range = {
                                'id': range_id,
                                'name': range_name,
                                'subnet': nr_subnet,
                                'vlan': nr_vlan,
                                'mdns_reflector': nr_mdns_reflector,
                                'gateway': nr_gateway,
                                'range_type': nr_range_type,
                                'translated_subnet': nr_translated_subnet,
                                'internet_only': nr_internet_only,
                                'local_ip': nr_local_ip,
                                'interface_index': site_native_range.get('index', ''),
                                'dhcp_settings': {
                                    'dhcp_type': nr_dhcp_type,
                                    'ip_range': nr_ip_range,
                                    'relay_group_id': None,
                                    'relay_group_name': nr_relay_group_name,
                                    'dhcp_microsegmentation': nr_dhcp_microsegmentation if nr_dhcp_microsegmentation else None
                                }
                            }
                            nr_lan_interface_entry["network_ranges"].append(cur_range)
                    else:
                        # Range on a non-default interface - match by interface name
                        nr_lan_interface_entry = next((lan_nic for lan_nic in nr_site_entry["lan_interfaces"] if ('default_lan' not in lan_nic or not lan_nic['default_lan']) and lan_nic.get('name') == nr_interface_name), None)
                        if nr_lan_interface_entry:
                            cur_range = {
                                'id': range_id,
                                'name': range_name,
                                'subnet': nr_subnet,
                                'vlan': nr_vlan,
                                'mdns_reflector': nr_mdns_reflector,
                                'gateway': nr_gateway,
                                'range_type': nr_range_type,
                                'translated_subnet': nr_translated_subnet,
                                'internet_only': nr_internet_only,
                                'local_ip': nr_local_ip,
                                'interface_index': nr_lan_interface_entry.get('index', ''),
                                'dhcp_settings': {
                                    'dhcp_type': nr_dhcp_type,
                                    'ip_range': nr_ip_range,
                                    'relay_group_id': None,
                                    'relay_group_name': nr_relay_group_name,
                                    'dhcp_microsegmentation': nr_dhcp_microsegmentation if nr_dhcp_microsegmentation else None
                                }
                            }
                            # Check if this is a native range on a secondary interface
                            if "subnet" in nr_lan_interface_entry and nr_subnet == nr_lan_interface_entry["subnet"]:
                                cur_range['native_range'] = True
                                del nr_lan_interface_entry["subnet"]

                            nr_lan_interface_entry["network_ranges"].append(cur_range)
                        else:
                            if hasattr(args, 'verbose') and args.verbose:
                                print(f"Skipping range {range_id}: interface '{nr_interface_name}' not found for subnet {nr_subnet}")
        
        # Prune attributes from json
        for site in processed_data['sites']:
            if '_interface_lookup' in site:
                del site['_interface_lookup']

        # With --strip-ids, make the export tenant-portable (see
        # strip_socket_site_ids's docstring for the exact field list) -
        # applied after every site is fully built, so this is a pure
        # post-build transform shared with `catocli export all
        # --strip-ids`'s post-processing pass.
        if hasattr(args, 'strip_ids') and args.strip_ids:
            processed_data = strip_socket_site_ids(processed_data)

        # Handle custom filename and timestamp
        if hasattr(args, 'json_filename') and args.json_filename:
            # User provided custom filename
            base_filename = args.json_filename
            # Remove .json extension if provided, we'll add it back
            if base_filename.endswith('.json'):
                base_filename = base_filename[:-5]
            
            if hasattr(args, 'append_timestamp') and args.append_timestamp:
                timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
                filename_template = f"{base_filename}_{timestamp}.json"
            else:
                filename_template = f"{base_filename}.json"
        else:
            # Use default filename template (bucket name = file prefix)
            file_prefix = bucket if bucket else "socket_sites"
            if hasattr(args, 'append_timestamp') and args.append_timestamp:
                timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
                filename_template = f"{file_prefix}_{{account_id}}_{timestamp}.json"
            else:
                filename_template = file_prefix + "_{account_id}.json"
        
        if hasattr(args, 'verbose') and args.verbose:
            if hasattr(args, 'json_filename') and args.json_filename:
                print(f"Using custom filename template: {filename_template}")
            else:
                print(f"Using default filename template: {filename_template}")
            
        merge_into = getattr(args, 'merge_into', None)
        if merge_into:
            merged_list, created, updated = merge_items_into_file(
                processed_data['sites'], merge_into, name_key='name', wrapper_key='sites',
            )
            print(f"\nMerged {len(processed_data['sites'])} site(s) into {merge_into} ({created} new, {updated} updated, {len(merged_list)} total)")
            return [{
                "success": True,
                "output_file": merge_into,
                "account_id": account_id,
                "count": len(processed_data['sites']),
                "merged_total": len(merged_list),
                "created": created,
                "updated": updated,
            }]

        # Write the processed data to file using the general-purpose function
        print(f"\nWriting data to file...")
        output_file = writeDataToFile(
            data=processed_data,
            args=args,
            account_id=account_id,
            default_filename_template=filename_template,
            default_directory="config_data"
        )

        print(f"\n Export completed successfully!")
        print(f"  Output file: {output_file}")
        print(f"  Total sites exported: {len(processed_data['sites'])}")

        return [{"success": True, "output_file": output_file, "account_id": account_id}]
            
    except Exception as e:
        # Get the current exception info
        exc_type, exc_value, exc_traceback = sys.exc_info()
        
        # Get the line number where the error occurred
        line_number = exc_traceback.tb_lineno
        filename = exc_traceback.tb_frame.f_code.co_filename
        function_name = exc_traceback.tb_frame.f_code.co_name
        
        # Get the full traceback as a string
        full_traceback = traceback.format_exc()
        
        # Create detailed error message
        error_details = {
            "error_type": exc_type.__name__,
            "error_message": str(exc_value),
            "line_number": line_number,
            "function_name": function_name,
            "filename": os.path.basename(filename),
            "full_traceback": full_traceback
        }
        
        # Print detailed error information
        print(f"ERROR: {exc_type.__name__}: {str(exc_value)}")
        print(f"Location: {os.path.basename(filename)}:{line_number} in {function_name}()")
        print(f"Full traceback:\n{full_traceback}")
        
        return [{"success": False, "error": str(e), "error_details": error_details}]


def export_socket_site_to_csv(args, configuration):
    """
    Export consolidated site and socket data to CSV format
    Creates main sites CSV and individual network ranges CSV files
    """
    try:
        # Get the processed data directly without creating JSON file
        processed_data = get_processed_site_data(args, configuration)
        
        if not processed_data or not processed_data.get('sites'):
            account_id = getAccountID(args, configuration)
            return [{"success": False, "error": "No sites data found to export", "account_id": account_id}]
        if hasattr(args, 'verbose') and args.verbose:
            print(f"DEBUG: processed_data "+json.dumps(processed_data, indent=4,sort_keys=True))


        account_id = getAccountID(args, configuration)
        output_files = []
        
        # Export main sites CSV
        print(f"\nExporting main sites CSV...")
        sites_csv_file = export_sites_to_csv(processed_data['sites'], args, account_id)
        output_files.append(sites_csv_file)
        
        # Export individual network ranges CSV files for each site
        total_sites = len(processed_data['sites'])
        print(f"\nExporting network ranges CSV files for {total_sites} Cato physical socket site(s)...")
        for idx, site in enumerate(processed_data['sites'], 1):
            site_name = site.get('name', 'Unknown')
            print(f"[{idx}/{total_sites}] Exporting network ranges CSV for: {site_name}")
            ranges_csv_file = export_network_ranges_to_csv(site, args, account_id)
            if ranges_csv_file:
                output_files.append(ranges_csv_file)
        
        print(f"\n CSV export completed successfully!")
        print(f"  Total files created: {len(output_files)}")
        
        return [{"success": True, "output_files": output_files, "account_id": account_id}]
        
    except Exception as e:
        exc_type, exc_value, exc_traceback = sys.exc_info()
        line_number = exc_traceback.tb_lineno
        filename = exc_traceback.tb_frame.f_code.co_filename
        function_name = exc_traceback.tb_frame.f_code.co_name
        full_traceback = traceback.format_exc()
        
        error_details = {
            "error_type": exc_type.__name__,
            "error_message": str(exc_value),
            "line_number": line_number,
            "function_name": function_name,
            "filename": os.path.basename(filename),
            "full_traceback": full_traceback
        }
        
        print(f"ERROR: {exc_type.__name__}: {str(exc_value)}")
        print(f"Location: {os.path.basename(filename)}:{line_number} in {function_name}()")
        print(f"Full traceback:\n{full_traceback}")
        
        return [{"success": False, "error": str(e), "error_details": error_details}]


def get_processed_site_data(args, configuration):
    """
    Get processed site data without writing to JSON file
    Reuses the logic from export_socket_site_to_json but returns data instead
    """
    processed_data = {'sites': []}
    
    # Load CLI settings
    settings = load_cli_settings()
    # Note: load_cli_settings() now returns embedded defaults if file cannot be loaded
    
    account_id = getAccountID(args, configuration)
    
    # Get siteIDs from args if provided
    site_ids = []
    if hasattr(args, 'siteIDs') and args.siteIDs:
        site_ids = [site_id.strip() for site_id in args.siteIDs.split(',') if site_id.strip()]
    
    if hasattr(args, 'verbose') and args.verbose:
        if site_ids:
            print(f"Found {len(site_ids)} site(s) matching the provided site IDs")
        else:
            print(f"Found {len(site_ids)} site(s) in account")

    if not site_ids:
        site_ids = None
    
    ###############################################################
    ## Call APIs to retrieve sites, interface and network ranges ##
    ###############################################################
    entity_sites = getEntityLookup(args, configuration, account_id, "site", site_ids, None)
    if not entity_sites or len(entity_sites) == 0:
        if site_ids:
            # User provided specific site IDs but none were found
            print(f"No sites found matching the provided site IDs: {', '.join(site_ids)}")
            print("Please verify the site IDs are correct and that they exist in this account.")
        else:
            # No site filter was provided but no sites exist at all
            print("No sites found in this account.")
        return None

    entity_sites, names_filter_error = _filter_entity_sites_by_name(entity_sites, args, verbose=hasattr(args, 'verbose') and args.verbose)
    if names_filter_error:
        return None

    total_sites = len(entity_sites)
    print(f"\nExporting Cato physical socket sites:\n")
    print(f"{total_sites} site(s) found...\n")

    # Get DHCP relay groups mapping once for the entire export
    dhcp_relay_groups = getDhcpRelayGroups(args, configuration, account_id)

    # Fetch accountSnapshot data for ALL sites up front, batched into as few
    # POSTs as possible (see getAccountSnapshotSitesMap), instead of one
    # getAccountSnapshot call per site inside the loop below.
    all_site_ids = [entity_site["entity"]["id"] for entity_site in entity_sites]
    snapshot_sites_map = getAccountSnapshotSitesMap(args, configuration, account_id, all_site_ids)

    for idx, entity_site in enumerate(entity_sites, 1):
        site_id = entity_site["entity"]["id"]
        entity_input = {"id":site_id,"type":"site"}
        snapshot_site = snapshot_sites_map.get(str(site_id), {})
        entity_network_interfaces = getEntityLookup(args, configuration, account_id, "networkInterface",None, entity_input)
        # Use networkRangeList API for accurate local_ip values
        network_range_items = getNetworkRangeList(args, configuration, account_id, site_id)
        # Also get siteRange entityLookup for interface name mapping (networkRangeList doesn't include interfaceName)
        entity_network_ranges = getEntityLookup(args, configuration, account_id, "siteRange", None, entity_input)

        connectionType = snapshot_site.get('infoSiteSnapshot', {}).get('connType', "")
        site_name = snapshot_site.get('infoSiteSnapshot', {}).get('name', 'Unknown')
                
        cur_site = {
            'wan_interfaces': [],
            'lan_interfaces': [],
            'native_range': {}
        }
        
        if connectionType not in settings["export_by_socket_type"]:
            print(f"[{idx}/{total_sites}] Ignoring cloud site: {site_name} (ID: {site_id})")
        else:
            print(f"[{idx}/{total_sites}] Processing physical socket site: {site_name} (ID: {site_id})")

            cur_site['id'] = site_id
            cur_site['name'] = snapshot_site.get('infoSiteSnapshot', {}).get('name')
            cur_site['description'] = snapshot_site.get('infoSiteSnapshot', {}).get('description')
            cur_site['connection_type'] = connectionType
            cur_site['type'] = snapshot_site.get('infoSiteSnapshot', {}).get('type')
            cur_site = populateSiteLocationData(args, configuration, account_id, site_id, snapshot_site, cur_site)
            
            # Create a map of interfaces from account snapshot for native range lookup
            site_interfaces = snapshot_site.get('infoSiteSnapshot', {}).get('interfaces', [])
            interface_lookup = {}  # Map interface ID to interface data

            # Build precedence map from devices.interfaces.naturalOrder
            # naturalOrder: 1 = ACTIVE, 2 = PASSIVE, 3 = LAST_RESORT
            precedence_map = {}  # Map interface ID to precedence string
            site_devices = snapshot_site.get('devices') or []
            for device in site_devices:
                device_interfaces = device.get('interfaces', [])
                for device_iface in device_interfaces:
                    iface_id = device_iface.get('id')
                    natural_order = device_iface.get('naturalOrder')
                    if iface_id and natural_order:
                        if natural_order == 1:
                            precedence_map[iface_id] = "ACTIVE"
                        elif natural_order == 2:
                            precedence_map[iface_id] = "PASSIVE"
                        elif natural_order == 3:
                            precedence_map[iface_id] = "LAST_RESORT"

            if hasattr(args, 'verbose') and args.verbose:
                print(f"DEBUG: Processing site {site_id} ({cur_site['name']}) with {len(site_interfaces)} interfaces")
                print(f"DEBUG: Built precedence map with {len(precedence_map)} entries: {precedence_map}")

            for interface in site_interfaces:
                role = interface.get('wanRoleInterfaceInfo', "")
                dest_type = interface.get('destType', "")
                interfaceName = interface.get('id', "")
                
                # Store interface data for lookup
                interface_lookup[interfaceName] = {
                    'dest_type': dest_type,
                    'name': interface.get('name', ""),
                    'role': role
                }
                
                # Process WAN interfaces
                if role is not None and role[0:3] == "wan":
                    cur_wan_interface = {}
                    if interfaceName[0:3] in ("WAN", "USB", "LTE"):
                        cur_wan_interface['id'] = site_id+":"+ interface.get('id', "")
                    else:
                        cur_wan_interface['id'] = site_id+":INT_"+ interface.get('id', "")
                    # Format WAN interface index: INT_X for numeric values, keep as-is for non-numeric
                    wan_interface_id = interface.get('id', "")
                    if isinstance(wan_interface_id, (int, str)) and str(wan_interface_id).isdigit():
                        cur_wan_interface['index'] = f"INT_{wan_interface_id}"
                    else:
                        cur_wan_interface['index'] = wan_interface_id
                    cur_wan_interface['name'] = interface.get('name', "")
                    cur_wan_interface['upstream_bandwidth'] = interface.get('upstreamBandwidth', 0)
                    cur_wan_interface['downstream_bandwidth'] = interface.get('downstreamBandwidth', 0)
                    cur_wan_interface['dest_type'] = dest_type
                    cur_wan_interface['role'] = role
                    # Get precedence from naturalOrder mapping, default to ACTIVE if not found
                    cur_wan_interface['precedence'] = precedence_map.get(wan_interface_id, "ACTIVE")
                    cur_site['wan_interfaces'].append(cur_wan_interface)
                
                # Process LAN_LAG_MEMBER interfaces
                elif dest_type == "LAN_LAG_MEMBER":
                    if hasattr(args, 'verbose') and args.verbose:            
                        print(f"DEBUG: Processing LAN_LAG_MEMBER interface for site {site_id}: {interface.get('name', '')} (id: {interface.get('id', '')})")
                    cur_lan_interface = {
                        'network_ranges': []
                    }
                    # LAN_LAG_MEMBER interfaces don't have a numeric ID, only index and name
                    cur_lan_interface['id'] = ''  # No ID for LAN_LAG_MEMBER
                    cur_lan_interface['name'] = interface.get('name', "")
                    # Format interface index: INT_X for numeric values, keep as-is for non-numeric
                    interface_id = interface.get('id', "")
                    if isinstance(interface_id, (int, str)) and str(interface_id).isdigit():
                        cur_lan_interface['index'] = f"INT_{interface_id}"
                    else:
                        cur_lan_interface['index'] = interface_id
                    cur_lan_interface['dest_type'] = dest_type
                    cur_site['lan_interfaces'].append(cur_lan_interface)
                    if hasattr(args, 'verbose') and args.verbose:
                        print(f"DEBUG: Added LAN_LAG_MEMBER interface: {cur_lan_interface}")
            
            # Store the interface lookup for later use
            cur_site['_interface_lookup'] = interface_lookup

            if site_id:
                processed_data['sites'].append(cur_site)
                if hasattr(args, 'verbose') and args.verbose:        
                    print(f"DEBUG: Added site {site_id} ({cur_site['name']}) with {len(cur_site['lan_interfaces'])} LAN interfaces")
        
        ##################################################################################
        ## Process entity lookup LAN network interfaces adding to site object by site_id##
        ##################################################################################
        for lan_ni in entity_network_interfaces:
            lan_ni_helper_fields = lan_ni.get("helperFields", {})
            lan_ni_entity_data = lan_ni.get('entity', {})
            lan_ni_site_id = str(lan_ni_helper_fields.get('siteId', ""))
            cur_site_entry = next((site for site in processed_data['sites'] if site['id'] == lan_ni_site_id), None)
            if cur_site_entry:
                cur_lan_interface = {'network_ranges': []}
                ni_interface_id = lan_ni_entity_data.get('id', "")
                ni_interface_name = lan_ni_helper_fields.get('interfaceName', "")
                lan_ni_subnet = str(lan_ni_helper_fields.get('subnet', ""))
                ni_index = lan_ni_helper_fields.get('interfaceId', "")
                ni_index = f"INT_{ni_index}" if isinstance(ni_index, (int, str)) and str(ni_index).isdigit() else ni_index
                # Use isDefault flag from API instead of hardcoded map
                is_default_interface = lan_ni_helper_fields.get('isDefault', False)
                
                if is_default_interface:
                    cur_site_entry["native_range"]["interface_id"] = ni_interface_id
                    cur_site_entry["native_range"]["interface_name"] = ni_interface_name
                    cur_site_entry["native_range"]["subnet"] = lan_ni_subnet
                    cur_site_entry["native_range"]["index"] = ni_index
                    
                    # Get interface details from the stored lookup data
                    interface_lookup = cur_site_entry.get('_interface_lookup', {})
                    interface_details = interface_lookup.get(str(lan_ni_helper_fields.get('interfaceId', '')), {})
                    native_range_dest_type = interface_details.get('dest_type', '')
                    cur_site_entry["native_range"]["dest_type"] = native_range_dest_type
                    
                    # Set lag_min_links to 1 for LAN_LAG_MASTER interfaces (API doesn't return this value)
                    lag_min_links = ''
                    if 'LAN_LAG_MASTER' in native_range_dest_type:
                        lag_min_links = '1'
                    cur_site_entry["native_range"]["lag_min_links"] = lag_min_links
                    
                    cur_site_entry['lan_interfaces'].append({"network_ranges": [], "default_lan": True})
                else:
                    cur_lan_interface['id'] = ni_interface_id
                    cur_lan_interface['name'] = ni_interface_name
                    cur_lan_interface['index'] = ni_index
                    cur_lan_interface['dest_type'] = lan_ni_helper_fields.get('destType', "")
                    # temporarily add subnet to interface to be used later to flag native range_range
                    cur_lan_interface['subnet'] = lan_ni_subnet
                    cur_site_entry['lan_interfaces'].append(cur_lan_interface)
            else:
                if hasattr(args, 'verbose') and args.verbose:
                    ni_interface_name = lan_ni_helper_fields.get('interfaceName', "")
                    ni_interface_id = lan_ni_entity_data.get('id', "")
                    print(f"WARNING: Site {lan_ni_site_id} not found in snapshot data, skipping interface {ni_interface_name} ({ni_interface_id})")
        
        #############################################################################
        ## Process network ranges using both APIs:                             ##
        ## - networkRangeList for accurate local_ip, gateway, dhcp data        ##
        ## - siteRange entityLookup for interfaceName mapping                  ##
        #############################################################################
        # Build range_id to interface_name mapping from siteRange entityLookup
        range_to_interface = {}
        for range_entity in entity_network_ranges:
            entity_id = range_entity.get('entity', {}).get('id', '')
            helper_fields = range_entity.get("helperFields", {})
            interface_name = helper_fields.get('interfaceName', '')
            if entity_id and interface_name:
                range_to_interface[entity_id] = interface_name

        # Get site entry for this site
        nr_site_entry = next((site for site in processed_data['sites'] if site['id'] == site_id), None)
        if nr_site_entry:
            site_native_range = nr_site_entry.get('native_range', {})

            for nr_item in network_range_items:
                if hasattr(args, 'verbose') and args.verbose:
                    print(f"Processing network range: {nr_item}")

                # Extract fields from networkRangeList API response
                range_id = nr_item.get('networkRangeId', "")
                range_name = nr_item.get('name', "")
                if range_name and " \\ " in range_name:
                    range_name = range_name.split(" \\ ").pop()

                nr_subnet = nr_item.get('subnet', None)
                # Single-host routed range (e.g. route-server peer) comes back as a bare IP;
                # the provider requires CIDR, so normalize "x.x.x.x" -> "x.x.x.x/32".
                if nr_subnet and "/" not in nr_subnet:
                    nr_subnet = nr_subnet + "/32"
                nr_vlan = nr_item.get('vlan', None)
                nr_mdns_reflector = nr_item.get('mdnsReflector', False)
                nr_internet_only = nr_item.get('internetOnly', False)
                nr_translated_subnet = nr_item.get('translatedSubnet', None)
                # Identity NAT (translated == real subnet) is a no-op the read API returns for no-NAT
                # ranges; re-sending it on create fails "Real IP range and translated IP range must have
                # the exact same subnet size" (compared against a differently-sized range) and is rejected
                # on tenants without Static Range Translation. Null it so translatedSubnet is omitted.
                # Mirrors the guard in 1-configs.tf and the JSON export path above.
                if nr_translated_subnet:
                    _nr_t_norm = nr_translated_subnet if "/" in nr_translated_subnet else nr_translated_subnet + "/32"
                    if _nr_t_norm == nr_subnet:
                        nr_translated_subnet = None

                # Non-native ranges use their OWN localIp (null for routed ranges).
                nr_local_ip = nr_item.get('localIp')
                # Native range ONLY: when localIp is null (HA/cloud) the socket's IP is exposed
                # as a management / Azure floating IP. Must NOT be applied to non-native ranges --
                # it would place the native IP outside their subnet.
                nr_native_local_ip = nr_local_ip or nr_item.get('primaryManagementIp') or nr_item.get('secondaryManagementIp') or nr_item.get('azureFloatingIp')
                nr_gateway = nr_item.get('gateway', None)
                # "254.254.254.254" is the API's sentinel for an Automatic gateway; emit null so the
                # provider omits it and the API auto-assigns (sending it fails "Gateway must be within Native Range").
                if nr_gateway == "254.254.254.254":
                    nr_gateway = None

                # Map rangeType from API to export format
                api_range_type = nr_item.get('rangeType', "")
                if api_range_type == "Routed":
                    nr_range_type = "Routed"
                elif api_range_type == "Direct":
                    nr_range_type = "Direct"
                elif api_range_type in ("Native", "SecondaryNative"):
                    nr_range_type = api_range_type  # pass native range types through (not VLAN)
                else:  # "VLAN" / unknown
                    nr_range_type = "VLAN"

                # DHCP settings from nested object
                dhcp_settings = nr_item.get('dhcpSettings', {}) or {}
                nr_dhcp_type = dhcp_settings.get('dhcpType', None)
                nr_ip_range = dhcp_settings.get('ipRange', None)
                # Treat "0.0.0.0" as null/empty
                if nr_ip_range == "0.0.0.0":
                    nr_ip_range = None
                nr_relay_group_id = dhcp_settings.get('relayGroupId', None)
                nr_dhcp_microsegmentation = dhcp_settings.get('dhcpMicrosegmentation', False)

                # Map relay group ID to name using the lookup
                nr_relay_group_name = dhcp_relay_groups.get(nr_relay_group_id) if nr_relay_group_id else None

                # For Routed/Direct, dhcp_type and vlan are not allowed by the provider
                if nr_range_type in ("Routed", "Direct"):
                    nr_dhcp_type = None
                    nr_vlan = None

                # Get interface name from the range_to_interface mapping (from siteRange entityLookup)
                nr_interface_name = range_to_interface.get(range_id, "")

                if hasattr(args, 'verbose') and args.verbose:
                    print(f"DEBUG: nr_subnet={nr_subnet}, nr_interface_name={nr_interface_name}, range_name={range_name}")
                    print(f"DEBUG: api_range_type={api_range_type}, nr_range_type={nr_range_type}")
                    print(f"DEBUG: nr_local_ip={nr_local_ip}, nr_gateway={nr_gateway}")

                # The site's native range is identified by its API type/name (+ matching subnet),
                # NOT by an interface-name match -- the native_range base often has no interface_name,
                # so an interface match would miss it and local_ip is lost.
                is_native_range = (api_range_type == "Native" or range_name == "Native Range") and (not site_native_range.get("subnet") or nr_subnet == site_native_range["subnet"])

                if is_native_range:
                    # Native range - populate the site_native_range object (native IP coalesce only)
                    site_native_range['subnet'] = nr_subnet
                    site_native_range['range_name'] = range_name
                    site_native_range['range_id'] = range_id
                    site_native_range['vlan'] = nr_vlan
                    site_native_range['mdns_reflector'] = nr_mdns_reflector
                    site_native_range['gateway'] = nr_gateway
                    site_native_range['internet_only'] = nr_internet_only
                    site_native_range['range_type'] = nr_range_type
                    site_native_range['translated_subnet'] = nr_translated_subnet
                    site_native_range['local_ip'] = nr_native_local_ip
                    site_native_range['dhcp_settings'] = {
                        'dhcp_type': nr_dhcp_type,
                        'ip_range': nr_ip_range,
                        'relay_group_id': None,
                        'relay_group_name': nr_relay_group_name,
                        'dhcp_microsegmentation': nr_dhcp_microsegmentation if nr_dhcp_microsegmentation else None
                    }
                elif site_native_range.get("interface_name", "") == nr_interface_name:
                    # Non-native range on the default interface
                    nr_lan_interface_entry = next((lan_nic for lan_nic in nr_site_entry["lan_interfaces"] if 'default_lan' in lan_nic and lan_nic['default_lan']), None)
                    if nr_lan_interface_entry:
                        cur_range = {
                            'id': range_id,
                            'name': range_name,
                            'subnet': nr_subnet,
                            'vlan': nr_vlan,
                            'mdns_reflector': nr_mdns_reflector,
                            'gateway': nr_gateway,
                            'range_type': nr_range_type,
                            'translated_subnet': nr_translated_subnet,
                            'internet_only': nr_internet_only,
                            'local_ip': nr_local_ip,
                            'dhcp_settings': {
                                'dhcp_type': nr_dhcp_type,
                                'ip_range': nr_ip_range,
                                'relay_group_id': None,
                                'relay_group_name': nr_relay_group_name,
                                'dhcp_microsegmentation': nr_dhcp_microsegmentation if nr_dhcp_microsegmentation else None
                            }
                        }
                        nr_lan_interface_entry["network_ranges"].append(cur_range)
                else:
                    # Range on a non-default interface - match by interface name
                    nr_lan_interface_entry = next((lan_nic for lan_nic in nr_site_entry["lan_interfaces"] if ('default_lan' not in lan_nic or not lan_nic['default_lan']) and lan_nic.get('name') == nr_interface_name), None)
                    if nr_lan_interface_entry:
                        cur_range = {
                            'id': range_id,
                            'name': range_name,
                            'subnet': nr_subnet,
                            'vlan': nr_vlan,
                            'mdns_reflector': nr_mdns_reflector,
                            'gateway': nr_gateway,
                            'range_type': nr_range_type,
                            'translated_subnet': nr_translated_subnet,
                            'internet_only': nr_internet_only,
                            'local_ip': nr_local_ip,
                            'dhcp_settings': {
                                'dhcp_type': nr_dhcp_type,
                                'ip_range': nr_ip_range,
                                'relay_group_id': None,
                                'relay_group_name': nr_relay_group_name,
                                'dhcp_microsegmentation': nr_dhcp_microsegmentation if nr_dhcp_microsegmentation else None
                            }
                        }
                        # Check if this is a native range on a secondary interface
                        if "subnet" in nr_lan_interface_entry and nr_subnet == nr_lan_interface_entry["subnet"]:
                            cur_range['native_range'] = True
                            del nr_lan_interface_entry["subnet"]

                        if hasattr(args, 'verbose') and args.verbose:
                            print(f"DEBUG: Adding range to non-default interface: {nr_interface_name}")
                            print(f"DEBUG: cur_range: {json.dumps(cur_range, indent=2, sort_keys=True)}")

                        nr_lan_interface_entry["network_ranges"].append(cur_range)
        
    return processed_data


def export_sites_to_csv(sites, args, account_id):
    """
    Export main sites data to CSV file in bulk-sites format
    One row per WAN interface, site attributes only on first row per site
    """
    # Handle custom filename and timestamp
    if hasattr(args, 'csv_filename') and args.csv_filename:
        base_filename = args.csv_filename
        if base_filename.endswith('.csv'):
            base_filename = base_filename[:-4]
        
        if hasattr(args, 'append_timestamp') and args.append_timestamp:
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            filename_template = f"{base_filename}_{timestamp}.csv"
        else:
            filename_template = f"{base_filename}.csv"
    else:
        if hasattr(args, 'append_timestamp') and args.append_timestamp:
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            filename_template = f"socket_sites_{{account_id}}_{timestamp}.csv"
        else:
            filename_template = "socket_sites_{account_id}.csv"
    
    # Replace account_id placeholder
    filename = format_export_filename_template(
        filename_template,
        account_id=account_id,
        no_account_suffix=getattr(args, 'no_account_suffix', False),
    )
    
    # Determine output directory
    output_dir = getattr(args, 'output_directory', None)
    if not output_dir:
        output_dir = 'config_data'
    if not os.path.isabs(output_dir):
        output_dir = os.path.join(os.getcwd(), output_dir)
    
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, filename)
    
    # Define CSV headers matching bulk-sites.csv format
    headers = [
        'site_id',
        'site_name',
        'wan_interface_id',
        'wan_interface_index',
        'wan_interface_name', 
        'wan_upstream_bw',
        'wan_downstream_bw',
        'wan_role',
        'wan_precedence',
        'site_type',
        'connection_type',
        'site_description',
        'native_range_id',
        'native_range_subnet',
        'native_range_local_ip',
        'native_range_translated_subnet',
        'native_range_vlan',
        'native_range_mdns_reflector',
        'native_range_type',
        'native_range_interface_id',
        'native_range_interface_index',
        'native_range_interface_name',
        'native_range_interface_dest_type',
        'native_range_interface_lag_min_links',
        'native_range_dhcp_type',
        'native_range_dhcp_ip_range',
        'native_range_dhcp_relay_group_id',
        'native_range_dhcp_relay_group_name',
        'native_range_dhcp_microsegmentation',
        'site_location_address',
        'site_location_city',
        'site_location_country_code',
        'site_location_state_code',
        'site_location_timezone',
        'license_id',
        'license_bw'
    ]
    
    rows = []
    total_interfaces = 0
    
    for site in sites:
        site_name = site.get('name', '')
        wan_interfaces = site.get('wan_interfaces', [])
        
        # Sort WAN interfaces to ensure 'wan_1' role appears first
        # This organizes the CSV so wan_1 interfaces are on the first line for each site
        def wan_interface_sort_key(interface):
            role = interface.get('role', '').lower()
            if role == 'wan_1':
                return 0  # wan_1 comes first
            elif role == 'wan_2':
                return 1
            elif role == 'wan_3':
                return 2
            elif role == 'wan_4':
                return 3
            else:
                return 9  # Unknown/other roles come last
        
        wan_interfaces.sort(key=wan_interface_sort_key)
        
        # If no WAN interfaces, create one empty row for the site
        if not wan_interfaces:
            wan_interfaces = [{}]  # Empty interface to ensure site is included
        
        for idx, wan_interface in enumerate(wan_interfaces):
            # Site-specific attributes only on first row per site
            is_first_interface = (idx == 0)
            
            # Calculate local IP from native range subnet if available
            native_range = site.get('native_range', {})
            native_subnet = native_range.get('subnet', '')
            
            if hasattr(args, 'verbose') and args.verbose and is_first_interface:
                print(f"\nDEBUG CSV: Site '{site_name}' native_range keys: {list(native_range.keys())}")
                print(f"DEBUG CSV: vlan={native_range.get('vlan', 'NOT SET')}")
                print(f"DEBUG CSV: gateway={native_range.get('gateway', 'NOT SET')}")
                print(f"DEBUG CSV: range_type={native_range.get('range_type', 'NOT SET')}")
                print(f"DEBUG CSV: translated_subnet={native_range.get('translated_subnet', 'NOT SET')}")
                print(f"DEBUG CSV: mdns_reflector={native_range.get('mdns_reflector', 'NOT SET')}")
            
            row = {
                'site_id': site.get('id', '') if is_first_interface else '',
                'site_name': site_name,
                'wan_interface_id': wan_interface.get('id', '') if wan_interface else '',
                'wan_interface_index': wan_interface.get('index', '') if wan_interface else '',
                'wan_interface_name': wan_interface.get('name', '') if wan_interface else '',
                'wan_upstream_bw': wan_interface.get('upstream_bandwidth', '') if wan_interface else '',
                'wan_downstream_bw': wan_interface.get('downstream_bandwidth', '') if wan_interface else '',
                'wan_role': wan_interface.get('role', '') if wan_interface else '',
                'wan_precedence': wan_interface.get('precedence', '') if wan_interface else '',
                
                # Site attributes - only populate on first interface row
                'site_type': site.get('type', '') if is_first_interface else '',
                'connection_type': site.get('connection_type', '') if is_first_interface else '',
                'site_description': site.get('description', '') if is_first_interface else '',
                'native_range_id': native_range.get('range_id', '') if is_first_interface else '',
                'native_range_subnet': native_subnet if is_first_interface else '',
                'native_range_local_ip': native_range.get('local_ip', '') if is_first_interface else '',
                'native_range_translated_subnet': native_range.get('translated_subnet', '') if is_first_interface else '',
                'native_range_vlan': native_range.get('vlan', '') if is_first_interface else '',
                'native_range_mdns_reflector': str(native_range.get('mdns_reflector', '')).upper() if is_first_interface and native_range.get('mdns_reflector') != '' else '' if is_first_interface else '',
                'native_range_type': native_range.get('range_type', '') if is_first_interface else '',
                'native_range_interface_id': native_range.get('interface_id', '') if is_first_interface else '',
                'native_range_interface_index': native_range.get('index', '') if is_first_interface else '',
                'native_range_interface_name': native_range.get('interface_name', '') if is_first_interface else '',
                'native_range_interface_dest_type': native_range.get('dest_type', '') if is_first_interface else '',
                'native_range_interface_lag_min_links': native_range.get('lag_min_links', '') if is_first_interface else '',
                'native_range_dhcp_type': native_range.get('dhcp_settings', {}).get('dhcp_type', '') if is_first_interface else '',
                'native_range_dhcp_ip_range': native_range.get('dhcp_settings', {}).get('ip_range', '') if is_first_interface else '',
                'native_range_dhcp_relay_group_id': native_range.get('dhcp_settings', {}).get('relay_group_id', '') if is_first_interface else '',
                'native_range_dhcp_relay_group_name': native_range.get('dhcp_settings', {}).get('relay_group_name', '') if is_first_interface else '',
                'native_range_dhcp_microsegmentation': 'TRUE' if is_first_interface and native_range.get('dhcp_settings', {}).get('dhcp_microsegmentation') else '',
                'site_location_address': site.get('site_location', {}).get('address', '') if is_first_interface else '',
                'site_location_city': site.get('site_location', {}).get('city', '') if is_first_interface else '',
                'site_location_country_code': site.get('site_location', {}).get('countryCode', '') if is_first_interface else '',
                'site_location_state_code': site.get('site_location', {}).get('stateCode', '') if is_first_interface else '',
                'site_location_timezone': site.get('site_location', {}).get('timezone', '') if is_first_interface else '',
                'license_id': '',
                'license_bw': ''
            }
            
            rows.append(row)
            total_interfaces += 1 if wan_interface else 0
    
    with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)
    
    # Clean up CSV: remove empty lines and ensure proper line endings
    clean_csv_file(filepath, verbose=hasattr(args, 'verbose') and args.verbose)
    
    if hasattr(args, 'verbose') and args.verbose:
        print(f"Exported {len(sites)} sites with {total_interfaces} WAN interfaces to {filepath}")
    
    return filepath


def export_network_ranges_to_csv(site, args, account_id):
    """
    Export network ranges for a single site to CSV file
    Structure: LAN interface as parent with network ranges as children
    First row per interface contains interface details, subsequent rows contain only network range details
    """
    site_name = site.get('name', '')
    if not site_name:
        return None
    
    # Sanitize site name for filename
    safe_site_name = "".join(c for c in site_name if c.isalnum() or c in ('-', '_')).rstrip()
    
    # Determine output directory
    output_dir = getattr(args, 'output_directory', None)
    if not output_dir:
        output_dir = 'config_data'
    if not os.path.isabs(output_dir):
        output_dir = os.path.join(os.getcwd(), output_dir)
    
    # Create sites_config subdirectory with account ID
    sites_config_dir = os.path.join(output_dir, f'sites_config_{account_id}')
    os.makedirs(sites_config_dir, exist_ok=True)
    
    filename = f"{safe_site_name}_network_ranges.csv"
    filepath = os.path.join(sites_config_dir, filename)
    
    # Define CSV headers - Reordered LAN interface columns first, then network range columns
    headers = [
        # LAN Interface columns (first 3 columns, lag_min_links 4th, is_native_range 5th, lan_interface_index 6th)
        'lan_interface_id', 
        'lan_interface_name', 
        'lan_interface_dest_type', 
        'lag_min_links', 
        'is_native_range', 
        'lan_interface_index',
        # Network Range columns (populated on all rows)
        'network_range_id', 
        'network_range_name', 
        'subnet', 
        'local_ip', 
        'gateway', 
        'translated_subnet', 
        'vlan', 
        'mdns_reflector', 
        'range_type', 
        'internet_only', 
        'dhcp_type', 
        'dhcp_ip_range', 
        'dhcp_relay_group_id', 
        'dhcp_relay_group_name', 
        'dhcp_microsegmentation'
    ]
    
    rows = []
    
    # Get the native range subnet from the site to exclude it from detailed CSV
    native_range_subnet = site.get('native_range', {}).get('subnet', '')
    
    # lag_min_links is hardcoded to 1 (calculation removed)
    
    # Process default LAN interface (from native_range) - ONLY if it has additional networks
    native_range = site.get('native_range', {})
    native_range_index = native_range.get('index', '')  # The default interface index from parent CSV
    default_lan_interfaces = [lan_nic for lan_nic in site.get('lan_interfaces', []) if lan_nic.get('default_lan', False)]
    
    if default_lan_interfaces:
        for default_lan_interface in default_lan_interfaces:
            interface_id = native_range.get('interface_id', '')
            interface_name = native_range.get('interface_name', '')
            interface_index = native_range.get('index', '')  # Use actual interface index like INT_5
            interface_dest_type = 'LAN'
            
            network_ranges = default_lan_interface.get('network_ranges', [])
            
            # For default_lan interfaces, process all ranges but skip native range
            # Only process non-native ranges (additional ranges)
            if network_ranges:
                # Process all ranges and only include non-native ranges
                for idx, network_range in enumerate(network_ranges):
                    current_subnet = network_range.get('subnet', '')
                    
                    # Skip the native range since it's managed at parent level
                    if current_subnet == native_range_subnet:
                        continue
                        
                    # First row for this interface includes interface details
                    is_first_range = (idx == 0)
                    
                    # For default_lan interfaces, all ranges are additional (is_native_range=FALSE)
                    # because the native range is already defined in the parent CSV
                    
                    row = {
                        # LAN Interface details - for default LAN interfaces, don't populate interface ID, name, type since managed at parent level
                        'lan_interface_id': '',  # Empty for default LAN interfaces (managed at parent level)
                        'lan_interface_name': '',  # Empty for default LAN interfaces (managed at parent level)
                        'lan_interface_dest_type': '',  # Empty for default LAN interfaces (managed at parent level)
                        'lag_min_links': '',  # Empty for default interfaces
                        'is_native_range': '',  # Always empty for default LAN interfaces (native is managed at parent level)
                        'lan_interface_index': interface_index,  # Populated for every row
                        
                        # Network Range details (on all rows)
                        'network_range_id': network_range.get('id', ''),
                        'network_range_name': network_range.get('name', ''),
                        'subnet': network_range.get('subnet', ''),
                        'local_ip': network_range.get('local_ip', ''),
                        'gateway': network_range.get('gateway', ''),
                        'translated_subnet': network_range.get('translated_subnet', ''),
                        'vlan': network_range.get('vlan', ''),
                        'mdns_reflector': str(network_range.get('mdns_reflector', False)).upper(),
                        'range_type': network_range.get('range_type', ''),
                        'internet_only': network_range.get('internet_only', ''),
                        'dhcp_type': network_range.get('dhcp_settings', {}).get('dhcp_type', ''),
                        'dhcp_ip_range': network_range.get('dhcp_settings', {}).get('ip_range', ''),
                        'dhcp_relay_group_id': network_range.get('dhcp_settings', {}).get('relay_group_id', ''),
                        'dhcp_relay_group_name': network_range.get('dhcp_settings', {}).get('relay_group_name', ''),
                        'dhcp_microsegmentation': 'TRUE' if network_range.get('dhcp_settings', {}).get('dhcp_microsegmentation') else ''
                    }
                    rows.append(row)
    
    # Process regular LAN interfaces and their network ranges
    for lan_interface in site.get('lan_interfaces', []):
        is_default_lan = lan_interface.get('default_lan', False)
        
        # Skip default_lan interfaces (already processed above)
        if is_default_lan:
            continue
            
        interface_id = lan_interface.get('id', '')
        interface_name = lan_interface.get('name', '')
        interface_index = lan_interface.get('index', '')
        interface_dest_type = lan_interface.get('dest_type', '')
        
        # Special handling for LAN_LAG_MEMBER interfaces
        if interface_dest_type == 'LAN_LAG_MEMBER':
            if hasattr(args, 'verbose') and args.verbose:
                print(f"DEBUG: Processing LAN_LAG_MEMBER interface in CSV export for site {site.get('name', '')}: {interface_name} (index: {interface_index})")
            # LAN_LAG_MEMBER interfaces get their own row with only interface details
            # They don't have is_native_range=TRUE and have no network range data
            row = {
                # LAN Interface details - only populate specific fields for LAN_LAG_MEMBER
                'lan_interface_id': '',  # LAN_LAG_MEMBER interfaces don't have IDs
                'lan_interface_name': interface_name,
                'lan_interface_dest_type': interface_dest_type,
                'lag_min_links': '',  # Empty for LAN_LAG_MEMBER
                'is_native_range': '',  # Empty - LAN_LAG_MEMBER should NOT have is_native_range=TRUE
                'lan_interface_index': interface_index,
                # Network Range details (all empty for LAN_LAG_MEMBER)
                'network_range_id': '',
                'network_range_name': '',
                'subnet': '',
                'local_ip': '',
                'gateway': '',
                'translated_subnet': '',
                'vlan': '',
                'mdns_reflector': '',
                'range_type': '',
                'internet_only': '',
                'dhcp_type': '',
                'dhcp_ip_range': '',
                'dhcp_relay_group_id': '',
                'dhcp_relay_group_name': '',
                'dhcp_microsegmentation': ''
            }
            rows.append(row)
            if hasattr(args, 'verbose') and args.verbose:
                print(f"DEBUG: Added LAN_LAG_MEMBER row to CSV: {row}")
            continue  # Skip to next interface
        
        # Handle regular (non-LAN_LAG_MEMBER) LAN interfaces
        network_ranges = lan_interface.get('network_ranges', [])
        
        # If no network ranges at all, create at least one row with just the LAN interface info
        # For regular LAN interfaces, mark as native range if this is the first/only interface
        if not network_ranges:
            # Set lag_min_links to 1 for LAN_LAG_MASTER interfaces (API doesn't return this value)
            lag_min_links_value = ''
            if 'LAN_LAG_MASTER' in interface_dest_type:
                lag_min_links_value = '1'
            
            row = {
                # LAN Interface details - first 3 columns reordered, lag_min_links 4th, is_native_range 5th, lan_interface_index 6th
                'lan_interface_id': interface_id,
                'lan_interface_name': interface_name,
                'lan_interface_dest_type': interface_dest_type,
                'lag_min_links': lag_min_links_value,  # Populated only for LAN_LAG_MASTER
                'is_native_range': 'TRUE',  # Mark as native range for non-default LAN interfaces with no additional ranges
                'lan_interface_index': interface_index,
                
                # Network Range details (empty since no additional ranges)
                'network_range_id': '',
                'network_range_name': '',
                'subnet': '',
                'local_ip': '',
                'gateway': '',
                'translated_subnet': '',
                'vlan': '',
                'mdns_reflector': '',
                'range_type': '',
                'internet_only': '',
                'dhcp_type': '',
                'dhcp_ip_range': '',
                'dhcp_relay_group_id': '',
                'dhcp_relay_group_name': '',
                'dhcp_microsegmentation': ''
            }
            rows.append(row)
        else:
            # Sort network ranges to put "Native Range" first
            def sort_network_ranges(nr):
                # Native Range should come first (return 0), all others come after (return 1)
                range_name = nr.get('name', '')
                return 0 if range_name == 'Native Range' else 1
            
            sorted_network_ranges = sorted(network_ranges, key=sort_network_ranges)
            
            # Process all network ranges and identify which one is the native range
            # Native range is identified by the range name being "Native Range" 
            for idx, network_range in enumerate(sorted_network_ranges):
                # First row for this interface includes interface details
                is_first_range = (idx == 0)
                
                # Identify native range by checking if the range name is "Native Range"
                current_range_name = network_range.get('name', '')
                is_native_range = (current_range_name == 'Native Range')
                
                # Set lag_min_links to 1 for LAN_LAG_MASTER interfaces (API doesn't return this value)
                lag_min_links_value = ''
                if is_first_range and 'LAN_LAG_MASTER' in interface_dest_type:
                    lag_min_links_value = '1'
                
                row = {
                    # LAN Interface details - first 3 columns reordered, lag_min_links 4th, is_native_range 5th, lan_interface_index 6th
                    'lan_interface_id': interface_id if is_first_range else '',
                    'lan_interface_name': interface_name if is_first_range else '',
                    'lan_interface_dest_type': interface_dest_type if is_first_range else '',
                    'lag_min_links': lag_min_links_value if is_first_range else '',  # Populated only for LAN_LAG_MASTER on first row
                    'is_native_range': 'TRUE' if is_native_range else '',  # TRUE only for native range, empty for others
                    'lan_interface_index': interface_index,  # Populated for every row
                    
                    # Network Range details (on all rows)
                    'network_range_id': network_range.get('id', ''),
                    'network_range_name': network_range.get('name', ''),
                    'subnet': network_range.get('subnet', ''),
                    'local_ip': network_range.get('local_ip', ''),
                    'gateway': network_range.get('gateway', ''),
                    'translated_subnet': network_range.get('translated_subnet', ''),
                    'vlan': network_range.get('vlan', ''),
                    'mdns_reflector': str(network_range.get('mdns_reflector', False)).upper(),
                    'range_type': network_range.get('range_type', ''),
                    'internet_only': network_range.get('internet_only', ''),
                    'dhcp_type': network_range.get('dhcp_settings', {}).get('dhcp_type', ''),
                    'dhcp_ip_range': network_range.get('dhcp_settings', {}).get('ip_range', ''),
                    'dhcp_relay_group_id': network_range.get('dhcp_settings', {}).get('relay_group_id', ''),
                    'dhcp_relay_group_name': network_range.get('dhcp_settings', {}).get('relay_group_name', ''),
                    'dhcp_microsegmentation': 'TRUE' if network_range.get('dhcp_settings', {}).get('dhcp_microsegmentation') else ''
                }
                rows.append(row)
    
    # If still no rows, it means the site only has the default LAN interface (managed at parent level)
    # In this case, create an empty CSV file - no entries needed since default interface is handled in parent CSV
    # This is correct behavior: sites with only default LAN interfaces should have empty site-level CSV files
    
    # Always create file now (removed the early return)
    # if not rows:
    #     return None
    
    with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)
    
    # Clean up CSV: remove empty lines and ensure proper line endings
    clean_csv_file(filepath, verbose=hasattr(args, 'verbose') and args.verbose)
    
    if hasattr(args, 'verbose') and args.verbose:
        print(f"Exported {len(rows)} network ranges for site '{site_name}' to {filepath}")
    
    return filepath


##########################################################################
########################### Helper functions #############################
##########################################################################

def populateSiteLocationData(args, configuration, account_id, site_id, site_data, cur_site):
    """
    Populate site location data using siteGeneralDetails API for timezone and stateCode.
    Falls back to accountSnapshot data for countryName and stateName (not in siteGeneralDetails).
    """
    # Get site location from siteGeneralDetails API (has timezone and stateCode)
    site_details = getSiteGeneralDetails(args, configuration, account_id, site_id)
    site_location = site_details.get('siteLocation', {}) or {}

    if hasattr(args, 'verbose') and args.verbose:
        print(f"Site {cur_site.get('name', site_id)}: siteGeneralDetails siteLocation = {json.dumps(site_location, indent=2)}")

    # Initialize site_location dict
    cur_site['site_location'] = {}

    # From siteGeneralDetails API (preferred source for these fields)
    cur_site['site_location']['timezone'] = site_location.get('timezone')
    cur_site['site_location']['stateCode'] = site_location.get('stateCode')
    cur_site['site_location']['countryCode'] = site_location.get('countryCode')
    cur_site['site_location']['city'] = resolve_canonical_city(site_location.get('cityName'), site_location.get('countryCode'), site_location.get('stateCode'))
    address = site_location.get('address')
    cur_site['site_location']['address'] = address if address != "" else None

    # From accountSnapshot (for countryName and stateName which are not in siteGeneralDetails)
    cur_site['site_location']['countryName'] = site_data.get('infoSiteSnapshot', {}).get('countryName')
    cur_site['site_location']['stateName'] = site_data.get('infoSiteSnapshot', {}).get('countryStateName')

    return cur_site

def getEntityLookup(args, configuration, account_id, entity_type, entity_ids=[], entity_input=[]):
    """
    Helper function to get entity lookup data for a specific entity type
    Implements pagination with increments of 50 records
    """
    #################################
    ## Get entity lookup for sites ##
    #################################
    all_items = []
    from_offset = 0
    limit = 50

    while True:
        entity_query = {
            "query": "query entityLookup ( $accountID:ID! $type:EntityType! $entityInput:EntityInput $entityIDs:[ID!] $from:Int $limit:Int ) { entityLookup ( accountID:$accountID type:$type parent:$entityInput entityIDs:$entityIDs from:$from limit:$limit ) { items { entity { id  name  type  } description helperFields } total  }  }",
            "variables": {
                "accountID": account_id,
                "type": entity_type,
                "from": from_offset,
                "limit": limit,
                "entityIDs": entity_ids,
                "entityInput": entity_input
            },
            "operationName": "entityLookup"
        }
        response = makeCall(args, configuration, entity_query)
        # Check for GraphQL errors in snapshot response
        if 'errors' in response:
            error_messages = [error.get('message', 'Unknown error') for error in response['errors']]
            raise Exception(f"Snapshot API returned errors: {', '.join(error_messages)}")

        if not response or 'data' not in response or 'entityLookup' not in response['data']:
            raise ValueError("Failed to retrieve snapshot data from API")

        items = response['data']['entityLookup']['items']
        if items is None:
            items = []

        # Append items from this page to all_items
        all_items.extend(items)

        items_count = len(items)
        if hasattr(args, 'verbose') and args.verbose:
            print(f"Retrieved {items_count} items for entity lookup - {entity_type} (offset: {from_offset})")

        # Stop if we received fewer items than the limit (last page)
        if items_count < limit:
            break

        # Increment offset for next page
        from_offset += limit

    if not all_items and hasattr(args, 'verbose') and args.verbose:
        print("No items found in entity lookup - "+ entity_type)

    return all_items

# Chunk size used to batch accountSnapshot(siteIDs:[...]) calls across many
# sites into as few POSTs as possible, instead of one POST per site. The
# accountSnapshot query already accepts a list of site IDs in a single call
# (see getAccountSnapshot below); calling it once per site in a tight loop
# (as the per-site export loop previously did) produces a rapid same-IP
# burst of sequential POSTs that can trip the Cato API edge's Imperva/
# Incapsula WAF rate/bot heuristics - returning an HTML challenge page
# instead of GraphQL JSON. Batching keeps the call count low (ceil(N/25)
# instead of N) while still bounding any single request's site count.
ACCOUNT_SNAPSHOT_CHUNK_SIZE = 25


def _chunked(seq, size):
    """Yield successive `size`-length chunks from `seq`."""
    for i in range(0, len(seq), size):
        yield seq[i:i + size]


def getAccountSnapshotSitesMap(args, configuration, account_id, site_ids):
    """
    Fetch accountSnapshot data for every site in `site_ids`, batching the
    siteIDs into chunks of ACCOUNT_SNAPSHOT_CHUNK_SIZE instead of issuing one
    getAccountSnapshot call per site. Returns a dict mapping
    str(site_id) -> that site's snapshot dict (the same per-site shape
    previously returned by snapshot_sites[0] for a single-site call).
    """
    sites_map = {}
    if not site_ids:
        return sites_map

    for chunk in _chunked(list(site_ids), ACCOUNT_SNAPSHOT_CHUNK_SIZE):
        snapshot_response = getAccountSnapshot(args, configuration, account_id, chunk)
        chunk_sites = snapshot_response.get('data', {}).get('accountSnapshot', {}).get('sites') or []
        for snapshot_site in chunk_sites:
            snapshot_site_id = snapshot_site.get('id')
            if snapshot_site_id is not None:
                sites_map[str(snapshot_site_id)] = snapshot_site

    return sites_map


def getAccountSnapshot(args, configuration, account_id, site_ids=None):
    snapshot_query = {
        "query": "query accountSnapshot ( $siteIDs:[ID!] $accountID:ID ) { accountSnapshot ( accountID:$accountID ) { id sites ( siteIDs:$siteIDs ) { id protoId connectivityStatusSiteSnapshot: connectivityStatus haStatusSiteSnapshot: haStatus { readiness wanConnectivity keepalive socketVersion } operationalStatusSiteSnapshot: operationalStatus lastConnected connectedSince popName devices { id name identifier connected haRole interfaces { connected id name physicalPort naturalOrder popName previousPopID previousPopName tunnelConnectionReason tunnelUptime tunnelRemoteIP tunnelRemoteIPInfoInterfaceSnapshot: tunnelRemoteIPInfo { ip countryCode countryName city state provider latitude longitude } type infoInterfaceSnapshot: info { id name upstreamBandwidth downstreamBandwidth upstreamBandwidthMbpsPrecision downstreamBandwidthMbpsPrecision destType wanRole } cellularInterfaceInfoInterfaceSnapshot: cellularInterfaceInfo { networkType simSlotId modemStatus isModemConnected iccid imei operatorName isModemSuspended apn apnSelectionMethod signalStrength isRoamingAllowed simNumber disconnectionReason isSimSlot1Detected isSimSlot2Detected } } lastConnected lastDuration connectedSince lastPopID lastPopName recentConnections { duration interfaceName deviceName lastConnected popName remoteIP remoteIPInfoRecentConnection: remoteIPInfo { ip countryCode countryName city state provider latitude longitude } } type deviceUptime socketInfo { id serial isPrimary platformSocketInfo: platform version versionUpdateTime } interfacesLinkState { id up mediaIn linkSpeed duplex hasAddress hasInternet hasTunnel } osType osVersion version versionNumber releaseGroup mfaExpirationTime mfaCreationTime internalIP } infoSiteSnapshot: info { name type description countryCode region countryName countryStateName cityName address isHA connType creationTime interfaces { id name upstreamBandwidth downstreamBandwidth upstreamBandwidthMbpsPrecision downstreamBandwidthMbpsPrecision destType wanRoleInterfaceInfo: wanRole } sockets { id serial isPrimary platformSocketInfo: platform version versionUpdateTime } ipsec { isPrimary catoIP remoteIP ikeVersion } } hostCount altWanStatus } users { id connectivityStatusUserSnapshot: connectivityStatus operationalStatusUserSnapshot: operationalStatus name deviceName uptime lastConnected version versionNumber popID popName remoteIP remoteIPInfoUserSnapshot: remoteIPInfo { ip countryCode countryName city state provider latitude longitude } internalIP osType osVersion devices { id name identifier connected haRole interfaces { connected id name physicalPort naturalOrder popName previousPopID previousPopName tunnelConnectionReason tunnelUptime tunnelRemoteIP tunnelRemoteIPInfoInterfaceSnapshot: tunnelRemoteIPInfo { ip countryCode countryName city state provider latitude longitude } type infoInterfaceSnapshot: info { id name upstreamBandwidth downstreamBandwidth upstreamBandwidthMbpsPrecision downstreamBandwidthMbpsPrecision destType wanRole } cellularInterfaceInfoInterfaceSnapshot: cellularInterfaceInfo { networkType simSlotId modemStatus isModemConnected iccid imei operatorName isModemSuspended apn apnSelectionMethod signalStrength isRoamingAllowed simNumber disconnectionReason isSimSlot1Detected isSimSlot2Detected } } lastConnected lastDuration connectedSince lastPopID lastPopName recentConnections { duration interfaceName deviceName lastConnected popName remoteIP remoteIPInfoRecentConnection: remoteIPInfo { ip countryCode countryName city state provider latitude longitude } } type deviceUptime socketInfo { id serial isPrimary platformSocketInfo: platform version versionUpdateTime } interfacesLinkState { id up mediaIn linkSpeed duplex hasAddress hasInternet hasTunnel } osType osVersion version versionNumber releaseGroup mfaExpirationTime mfaCreationTime internalIP } connectedInOffice infoUserSnapshot: info { name status email creationTime phoneNumber origin authMethod } recentConnections { duration interfaceName deviceName lastConnected popName remoteIP remoteIPInfo { ip countryCode countryName city state provider latitude longitude } } } timestamp }  }",
        "variables": {
            "accountID": account_id,
            "siteIDs": site_ids
        },
        "operationName": "accountSnapshot"
    }
    response = makeCall(args, configuration, snapshot_query)

    # Check for GraphQL errors in snapshot response
    if 'errors' in response:
        error_messages = [error.get('message', 'Unknown error') for error in response['errors']]
        raise Exception(f"Snapshot API returned errors: {', '.join(error_messages)}")
    
    if not response or 'data' not in response or 'accountSnapshot' not in response['data']:
        raise ValueError("Failed to retrieve snapshot data from API")
    
    if not response or 'sites' not in response['data']['accountSnapshot'] or response['data']['accountSnapshot']['sites'] is None:
        # Instead of raising an exception, return an empty response structure
        response['data']['accountSnapshot']['sites'] = []

    return response

def getNetworkRangeList(args, configuration, account_id, site_id):
    """
    Get network ranges for a site using the networkRangeList API.
    Returns list of network range items with direct localIp field.
    This replaces the entityLookup for siteRange to get accurate local_ip values.
    """
    query = {
        "query": """query networkRangeList($accountID: ID!, $input: NetworkRangeListInput!) {
            site(accountId: $accountID) {
                networkRangeList(input: $input) {
                    items {
                        azureFloatingIp
                        dhcpSettings {
                            dhcpMicrosegmentation
                            dhcpType
                            ipRange
                            leaseTimeSettings { leaseTime timeUnit }
                            relayGroupId
                        }
                        gateway
                        internetOnly
                        localIp
                        primaryManagementIp
                        secondaryManagementIp
                        mdnsReflector
                        name
                        networkRangeId
                        rangeType
                        subnet
                        translatedSubnet
                        vlan
                    }
                    total
                }
            }
        }""",
        "variables": {
            "input": {"site": {"by": "ID", "input": site_id}},
            "accountID": account_id
        },
        "operationName": "networkRangeList"
    }
    response = makeCall(args, configuration, query)

    if 'errors' in response:
        error_messages = [error.get('message', 'Unknown error') for error in response['errors']]
        raise Exception(f"networkRangeList API returned errors: {', '.join(error_messages)}")

    if not response or 'data' not in response or 'site' not in response['data']:
        raise ValueError("Failed to retrieve networkRangeList data from API")

    network_range_list = response['data']['site'].get('networkRangeList', {})
    items = network_range_list.get('items', []) if network_range_list else []

    if hasattr(args, 'verbose') and args.verbose:
        print(f"Retrieved {len(items)} network ranges for site {site_id} via networkRangeList API")

    return items if items else []

def getDhcpRelayGroups(args, configuration, account_id):
    """
    Get all DHCP relay groups for an account to map IDs to names.
    The networkRangeList API only returns relayGroupId, not the name,
    so we need this lookup to populate relay_group_name in exports.
    """
    relay_groups = getEntityLookup(args, configuration, account_id, "dhcpRelayGroup", None, None)
    relay_map = {}
    for group in relay_groups:
        group_id = group.get('entity', {}).get('id')
        group_name = group.get('entity', {}).get('name')
        if group_id and group_name:
            relay_map[group_id] = group_name

    if hasattr(args, 'verbose') and args.verbose:
        print(f"Retrieved {len(relay_map)} DHCP relay groups for account {account_id}")

    return relay_map


def getAllocatedIpsByIp(args, configuration, account_id):
    """Map each PoP-allocated IP address -> its display name/description, so an
    IPSec site's Cato-side endpoint IP (accountSnapshot info.ipsec.catoIP, which
    IS a PoP-allocated IP) can be recorded by the allocation's stable identity
    rather than the raw IP. The display name is synthesized as "<pop> - <ip>",
    matching export_allocated_ips_to_json / the CMA entity name and the join key
    the bulk module's allocated-IP remap uses. Keyed by ip:
    {ip: {"name": "<pop> - <ip>", "description": "...", "pop": "<pop>"}}."""
    query = {
        "query": (
            "query popLocationsAllocatedIpList ( $accountId:ID! "
            "$popLocationAllocatedIpInput:PopLocationAllocatedIpInput! ) "
            "{ popLocations ( accountId:$accountId ) { allocatedIpList "
            "( input:$popLocationAllocatedIpInput ) { allocatedIp "
            "{ id ip description allocationType popLocation { id name } } "
            "paging { total } } } }"
        ),
        "variables": {"accountId": account_id, "popLocationAllocatedIpInput": {}},
        "operationName": "popLocationsAllocatedIpList",
    }
    response = makeCall(args, configuration, query)
    items = (((response or {}).get('data') or {}).get('popLocations') or {}).get(
        'allocatedIpList') or {}
    allocated = items.get('allocatedIp') or []
    ip_map = {}
    for item in allocated:
        ip = item.get('ip') or ""
        pop_name = ((item.get('popLocation') or {}).get('name')) or ""
        if ip:
            ip_map[ip] = {
                "name": f"{pop_name} - {ip}",
                "description": item.get('description') or "",
                "pop": pop_name,
            }
    if hasattr(args, 'verbose') and args.verbose:
        print(f"Retrieved {len(ip_map)} allocated IPs for IPSec endpoint resolution")
    return ip_map


def buildIpsecEndpoints(snapshot_site, allocated_ip_map):
    """Build the cato_ipsec_site `ipsec` block from the account snapshot's
    info.ipsec[] endpoints -- the publicCatoIp/destination data that the site
    config / entityLookup does NOT carry, so a plain ipsec_sites export omits it
    and the bulk module then can't satisfy the API's "publicCatoIp is mandatory
    for IPv4 destination" rule. Each endpoint's catoIP is a PoP-allocated IP;
    resolve it to that allocation's display name + description (cross-tenant
    remap join key) since the Cato-side IP is reassigned per target tenant. An
    endpoint with an IPv4 catoIP -> destination_type "IPv4" + public_cato_ip_name;
    an endpoint with no catoIP -> "FQDN" (no publicCatoIp needed)."""
    endpoints = ((snapshot_site or {}).get('infoSiteSnapshot') or {}).get('ipsec') or []
    ipsec = {}
    for ep in endpoints:
        cato_ip = ep.get('catoIP') or ""
        key = 'primary' if ep.get('isPrimary') else 'secondary'
        alloc = allocated_ip_map.get(cato_ip) if cato_ip else None
        ipsec[key] = {
            "destination_type": "IPv4" if cato_ip else "FQDN",
            "cato_ip": cato_ip,
            "public_cato_ip_name": alloc.get("name") if alloc else None,
            "public_cato_ip_description": alloc.get("description") if alloc else None,
        }
    return ipsec


def getCloudInterconnectConnectionId(args, configuration, account_id, site_id, ha_role):
    """Resolve the physical-connection id for one (site, HA role) pair. A
    Cloud Interconnect site has at most one connection per HA role
    (PRIMARY/SECONDARY) - a site with no secondary connection makes the API
    return a GraphQL "connection not found" error for that role, which is a
    normal "this role has nothing" outcome here, not a failure, so it's
    swallowed and None is returned instead of propagating makeCall's
    exception."""
    query = {
        "query": (
            "query site ($cloudInterconnectPhysicalConnectionIdInput:"
            "CloudInterconnectPhysicalConnectionIdInput! $accountId:ID!) "
            "{ site(accountId:$accountId){ cloudInterconnectPhysicalConnectionId"
            "(input:$cloudInterconnectPhysicalConnectionIdInput){ id } } }"
        ),
        "variables": {
            "accountId": account_id,
            "cloudInterconnectPhysicalConnectionIdInput": {
                "haRole": ha_role,
                "site": {"by": "ID", "input": str(site_id)},
            },
        },
        "operationName": "site",
    }
    try:
        response = makeCall(args, configuration, query)
    except Exception as e:
        if "connection not found" in str(e).lower():
            return None
        raise
    conn = (((response or {}).get('data') or {}).get('site') or {}).get(
        'cloudInterconnectPhysicalConnectionId') or {}
    return conn.get('id')


def getCloudInterconnectPhysicalConnection(args, configuration, account_id, connection_id):
    """Fetch the full config (+ child fields) of one physical connection by
    id - the complete field set exposed by query.site.cloudInterconnectPhysicalConnection
    (see models/query.site.cloudInterconnectPhysicalConnection.json): identity
    (id, haRole, site, popLocation), encapsulation (encapsulationMethod, vlan,
    cVlan, sVlan), bandwidth (upstreamBwLimit, downstreamBwLimit), and BGP
    routing (subnet, privateCatoIp, privateSiteIp, serviceProviderName)."""
    query = {
        "query": (
            "query site ($cloudInterconnectPhysicalConnectionInput:"
            "CloudInterconnectPhysicalConnectionInput! $accountId:ID!) "
            "{ site(accountId:$accountId){ cloudInterconnectPhysicalConnection"
            "(input:$cloudInterconnectPhysicalConnectionInput){ id haRole "
            "popLocation{ id name } site{ id name } encapsulationMethod "
            "downstreamBwLimit upstreamBwLimit subnet privateCatoIp "
            "privateSiteIp serviceProviderName vlan cVlan sVlan } } }"
        ),
        "variables": {
            "accountId": account_id,
            "cloudInterconnectPhysicalConnectionInput": {"id": connection_id},
        },
        "operationName": "site",
    }
    response = makeCall(args, configuration, query)
    conn = (((response or {}).get('data') or {}).get('site') or {}).get(
        'cloudInterconnectPhysicalConnection') or {}
    return conn


def getCloudInterconnectConnections(args, configuration, account_id, site_id):
    """Build the `connections` list for one Cloud Interconnect site: resolve
    the PRIMARY and SECONDARY physical-connection ids, fetch each one's full
    config for the ones that exist, and return them tagged with ha_role.
    Only HA roles that actually have a connection are included."""
    connections = []
    for ha_role in ("PRIMARY", "SECONDARY"):
        connection_id = getCloudInterconnectConnectionId(args, configuration, account_id, site_id, ha_role)
        if not connection_id:
            continue
        conn = getCloudInterconnectPhysicalConnection(args, configuration, account_id, connection_id)
        if not conn:
            continue
        conn = dict(conn)
        conn['ha_role'] = ha_role
        connections.append(conn)
    return connections


WBR_INDEX_PATTERN = re.compile(r'^WBR\d+$')


def _is_wifi_radio_interface(interface_index, interface_id, wifi_interface_ids):
    """True if a LAN interface (identified by its index/id) is actually a
    WiFi radio's network interface (e.g. WBR1) - meaning it's owned by a
    cato_wifi_ssid resource, not a separate cato_lan_interface. wifi_ssids'
    network_interface_id is matched first; ^WBR\\d+$ is a fallback in case a
    site has WiFi hardware whose SSID list call didn't come back (or came
    back empty) for some reason."""
    candidates = {str(interface_index or ""), str(interface_id or "")}
    if candidates & wifi_interface_ids:
        return True
    return any(WBR_INDEX_PATTERN.match(c) for c in candidates if c)


def getWifiSsidList(args, configuration, account_id, site_id):
    """
    Get the WiFi SSIDs configured on a site, mapped to the export's
    snake_case shape. Note the response list key is "wifiSsid", not "items"
    (data.site.wifiSsidList.wifiSsid[]). The API cannot return the real
    passkey, so for PSK-mode SSIDs the export emits a placeholder
    security.psk.passkey = "CHANGE_ME" (a PSK SSID cannot be created without
    one); the operator rotates it to the real passkey in the CMA, or overrides
    it via the module's wifi_ssid_passkeys variable, after apply.
    """
    query = {
        "query": (
            "query siteWifiSsidList ( $accountID:ID! $input:WifiSsidListInput! ) "
            "{ site ( accountId:$accountID ) { wifiSsidList ( input:$input ) { wifiSsid "
            "{ id networkInterfaceId name band category enabled visible internetOnly "
            "subnet localIp mdnsEnabled microsegmentationEnabled dhcp { dhcpSubnet } "
            "security { mode authProtocol trackAuthentication } } } } }"
        ),
        "variables": {
            "accountID": account_id,
            "input": {"site": {"by": "ID", "input": site_id}},
        },
        "operationName": "siteWifiSsidList",
    }
    response = makeCall(args, configuration, query)

    if 'errors' in response:
        error_messages = [error.get('message', 'Unknown error') for error in response['errors']]
        raise Exception(f"wifiSsidList API returned errors: {', '.join(error_messages)}")

    wifi_ssid_list = (response.get('data') or {}).get('site', {}).get('wifiSsidList') or {}
    items = wifi_ssid_list.get('wifiSsid') or []

    output_ssids = []
    for ssid in items:
        dhcp = ssid.get('dhcp') or {}
        dhcp_subnet = dhcp.get('dhcpSubnet')
        security = ssid.get('security') or {}

        output_ssids.append({
            "id": ssid.get('id'),
            "name": ssid.get('name'),
            "network_interface_id": ssid.get('networkInterfaceId'),
            "band": ssid.get('band'),
            "category": ssid.get('category'),
            "enabled": ssid.get('enabled'),
            "visible": ssid.get('visible'),
            "internet_only": ssid.get('internetOnly'),
            "subnet": ssid.get('subnet'),
            "local_ip": ssid.get('localIp'),
            "mdns_enabled": ssid.get('mdnsEnabled'),
            "microsegmentation_enabled": ssid.get('microsegmentationEnabled'),
            "dhcp": {"dhcp_subnet": dhcp_subnet} if dhcp_subnet else None,
            "security": {
                "mode": security.get('mode'),
                "auth_protocol": security.get('authProtocol'),
                "track_authentication": security.get('trackAuthentication'),
                # The API never returns the real passkey, but a PSK-mode SSID cannot
                # be created without one. Emit a placeholder so the exported config
                # applies; the operator rotates it to the real PSK in the CMA after.
                **({"psk": {"passkey": "CHANGE_ME"}} if security.get('mode') == 'PSK' else {}),
            },
        })

    # Deterministic order - the API does not guarantee stable order, which
    # otherwise produces diff noise across repeated exports of an unchanged
    # site (same principle applied to every other exported nested list).
    output_ssids.sort(key=lambda s: (s.get('name') or '').lower())

    if hasattr(args, 'verbose') and args.verbose:
        print(f"Retrieved {len(output_ssids)} WiFi SSID(s) for site {site_id}")

    return output_ssids

def getSiteGeneralDetails(args, configuration, account_id, site_id):
    """
    Get site general details including location data (timezone, stateCode).
    Returns the siteGeneralDetails object with siteLocation.
    This provides accurate timezone and stateCode values directly from the API.
    """
    query = {
        "query": """query siteGeneralDetails($accountID: ID!, $siteRefInput: SiteRefInput!) {
            site(accountId: $accountID) {
                siteGeneralDetails(site: $siteRefInput) {
                    siteLocation {
                        address
                        cityName
                        countryCode
                        stateCode
                        timezone
                    }
                }
            }
        }""",
        "variables": {
            "accountID": account_id,
            "siteRefInput": {"by": "ID", "input": site_id}
        },
        "operationName": "siteGeneralDetails"
    }
    response = makeCall(args, configuration, query)

    if 'errors' in response:
        error_messages = [error.get('message', 'Unknown error') for error in response['errors']]
        raise Exception(f"siteGeneralDetails API returned errors: {', '.join(error_messages)}")

    if not response or 'data' not in response or 'site' not in response['data']:
        raise ValueError("Failed to retrieve siteGeneralDetails data from API")

    site_details = response['data']['site'].get('siteGeneralDetails', {})

    if hasattr(args, 'verbose') and args.verbose:
        site_location = site_details.get('siteLocation', {}) if site_details else {}
        print(f"Retrieved siteGeneralDetails for site {site_id}: timezone={site_location.get('timezone')}, stateCode={site_location.get('stateCode')}")

    return site_details if site_details else {}


def _export_sites_bucket_dispatcher(args, configuration, bucket):
    """Shared JSON-only dispatcher for the non-socket site-type exports."""
    if getattr(args, 'export_format', 'json') == 'csv':
        return [{"success": False, "error": f"{bucket} export is JSON-only (CSV support may come later)"}]
    return export_socket_site_to_json(args, configuration, bucket=bucket)


def export_vsocket_sites_dispatcher(args, configuration):
    return _export_sites_bucket_dispatcher(args, configuration, 'vsocket_sites')


def export_ipsec_sites_dispatcher(args, configuration):
    return _export_sites_bucket_dispatcher(args, configuration, 'ipsec_sites')


def export_interconnect_sites_dispatcher(args, configuration):
    return _export_sites_bucket_dispatcher(args, configuration, 'interconnect_sites')
