"""Device tools - WARP devices, registrations, policies, posture, managed networks."""

from typing import Any

from mcp.server.fastmcp import FastMCP

from cloudflare_zt_mcp_server.api_client import (
    api_get,
    api_post,
    api_put,
    api_patch,
    api_delete,
)


def register_device_tools(mcp: FastMCP) -> None:

    # ── Physical Devices ──

    @mcp.tool()
    def list_devices(
        search: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> str:
        """List all WARP devices enrolled in Zero Trust."""
        try:
            params: dict[str, Any] = {}
            if search:
                params["search"] = search
            if page:
                params["page"] = page
            if per_page:
                params["per_page"] = per_page
            return api_get("devices/physical-devices", params or None)
        except Exception as e:
            return f"Error listing devices: {e}"

    @mcp.tool()
    def get_device(device_id: str) -> str:
        """Get a single WARP device."""
        try:
            return api_get(f"devices/physical-devices/{device_id}")
        except Exception as e:
            return f"Error getting device: {e}"

    @mcp.tool()
    def delete_device(device_id: str) -> str:
        """Delete a WARP device."""
        try:
            return api_delete(f"devices/physical-devices/{device_id}")
        except Exception as e:
            return f"Error deleting device: {e}"

    @mcp.tool()
    def revoke_device(device_id: str) -> str:
        """Revoke all registrations for a WARP device."""
        try:
            return api_post(f"devices/physical-devices/{device_id}/revoke")
        except Exception as e:
            return f"Error revoking device: {e}"

    # ── Registrations ──

    @mcp.tool()
    def list_device_registrations(
        page: int | None = None, per_page: int | None = None
    ) -> str:
        """List all device registrations."""
        try:
            params: dict[str, Any] = {}
            if page:
                params["page"] = page
            if per_page:
                params["per_page"] = per_page
            return api_get("devices/registrations", params or None)
        except Exception as e:
            return f"Error listing device registrations: {e}"

    @mcp.tool()
    def get_device_registration(registration_id: str) -> str:
        """Get a single device registration."""
        try:
            return api_get(f"devices/registrations/{registration_id}")
        except Exception as e:
            return f"Error getting device registration: {e}"

    @mcp.tool()
    def delete_device_registration(registration_id: str) -> str:
        """Delete a device registration."""
        try:
            return api_delete(f"devices/registrations/{registration_id}")
        except Exception as e:
            return f"Error deleting device registration: {e}"

    @mcp.tool()
    def revoke_device_registrations(registration_ids: list[str]) -> str:
        """Revoke one or more device registrations by ID."""
        try:
            return api_post("devices/registrations/revoke", registration_ids)
        except Exception as e:
            return f"Error revoking registrations: {e}"

    @mcp.tool()
    def unrevoke_device_registrations(registration_ids: list[str]) -> str:
        """Unrevoke previously revoked device registrations."""
        try:
            return api_post("devices/registrations/unrevoke", registration_ids)
        except Exception as e:
            return f"Error unrevoking registrations: {e}"

    # ── Default Device Policy ──

    @mcp.tool()
    def get_default_device_policy() -> str:
        """Get the default device settings policy."""
        try:
            return api_get("devices/policy")
        except Exception as e:
            return f"Error getting default device policy: {e}"

    @mcp.tool()
    def update_default_device_policy(updates: dict[str, Any]) -> str:
        """Update the default device settings policy."""
        try:
            return api_patch("devices/policy", updates)
        except Exception as e:
            return f"Error updating default device policy: {e}"

    @mcp.tool()
    def get_device_policy_split_tunnel_excludes() -> str:
        """Get the split tunnel exclude list (routes NOT sent through WARP)."""
        try:
            return api_get("devices/policy/exclude")
        except Exception as e:
            return f"Error getting split tunnel excludes: {e}"

    @mcp.tool()
    def set_device_policy_split_tunnel_excludes(
        excludes: list[dict[str, Any]],
    ) -> str:
        """Set the split tunnel exclude list. Each item: {address: 'cidr', description: 'note', host: 'hostname'}."""
        try:
            return api_put("devices/policy/exclude", excludes)
        except Exception as e:
            return f"Error setting split tunnel excludes: {e}"

    @mcp.tool()
    def get_device_policy_split_tunnel_includes() -> str:
        """Get the split tunnel include list (routes sent through WARP)."""
        try:
            return api_get("devices/policy/include")
        except Exception as e:
            return f"Error getting split tunnel includes: {e}"

    @mcp.tool()
    def set_device_policy_split_tunnel_includes(
        includes: list[dict[str, Any]],
    ) -> str:
        """Set the split tunnel include list. Each item: {address: 'cidr', description: 'note', host: 'hostname'}."""
        try:
            return api_put("devices/policy/include", includes)
        except Exception as e:
            return f"Error setting split tunnel includes: {e}"

    @mcp.tool()
    def get_device_policy_fallback_domains() -> str:
        """Get the local domain fallback list (domains resolved outside Gateway)."""
        try:
            return api_get("devices/policy/fallback_domains")
        except Exception as e:
            return f"Error getting fallback domains: {e}"

    @mcp.tool()
    def set_device_policy_fallback_domains(
        domains: list[dict[str, Any]],
    ) -> str:
        """Set the local domain fallback list. Each item: {suffix: 'domain', description: 'note', dns_server: ['ip']}."""
        try:
            return api_put("devices/policy/fallback_domains", domains)
        except Exception as e:
            return f"Error setting fallback domains: {e}"

    @mcp.tool()
    def get_device_policy_certificates() -> str:
        """Get device certificate provisioning status."""
        try:
            return api_get("devices/policy/certificates")
        except Exception as e:
            return f"Error getting certificate status: {e}"

    @mcp.tool()
    def enable_device_policy_certificates(enabled: bool) -> str:
        """Enable or disable device certificate provisioning."""
        try:
            return api_patch("devices/policy/certificates", {"enabled": enabled})
        except Exception as e:
            return f"Error updating certificate provisioning: {e}"

    # ── Custom Device Policies ──

    @mcp.tool()
    def list_custom_device_policies() -> str:
        """List all custom device settings policies."""
        try:
            return api_get("devices/policies")
        except Exception as e:
            return f"Error listing custom device policies: {e}"

    @mcp.tool()
    def get_custom_device_policy(policy_id: str) -> str:
        """Get a single custom device settings policy."""
        try:
            return api_get(f"devices/policy/{policy_id}")
        except Exception as e:
            return f"Error getting custom device policy: {e}"

    @mcp.tool()
    def create_custom_device_policy(
        name: str,
        match: str,
        precedence: int,
        enabled: bool = True,
        description: str | None = None,
        allow_mode_switch: bool | None = None,
        allow_updates: bool | None = None,
        allowed_to_leave: bool | None = None,
        auto_connect: int | None = None,
        captive_portal: int | None = None,
        switch_locked: bool | None = None,
        disable_auto_fallback: bool | None = None,
        service_mode_v2: dict[str, Any] | None = None,
        support_url: str | None = None,
    ) -> str:
        """Create a custom device settings policy. Match is a wirefilter expression. Only three fields are supported: identity.email (e.g. 'identity.email in {"user@example.com"}'), os.name (e.g. 'os.name == "mac"', values: mac, windows, linux, android, ios, chromeos), and os.version (e.g. 'os.version == "14.0"'). Network/IP fields are NOT supported in device policy match expressions. Combine with 'and' for multiple conditions."""
        try:
            body: dict[str, Any] = {
                "name": name,
                "match": match,
                "precedence": precedence,
                "enabled": enabled,
            }
            if description:
                body["description"] = description
            for key, val in {
                "allow_mode_switch": allow_mode_switch,
                "allow_updates": allow_updates,
                "allowed_to_leave": allowed_to_leave,
                "auto_connect": auto_connect,
                "captive_portal": captive_portal,
                "switch_locked": switch_locked,
                "disable_auto_fallback": disable_auto_fallback,
                "service_mode_v2": service_mode_v2,
                "support_url": support_url,
            }.items():
                if val is not None:
                    body[key] = val
            return api_post("devices/policy", body)
        except Exception as e:
            return f"Error creating custom device policy: {e}"

    @mcp.tool()
    def update_custom_device_policy(
        policy_id: str, updates: dict[str, Any]
    ) -> str:
        """Update a custom device settings policy. Note: requires a standard API token, not a cfut_ user token."""
        try:
            return api_patch(f"devices/policy/{policy_id}", updates)
        except Exception as e:
            return f"Error updating custom device policy: {e}"

    @mcp.tool()
    def delete_custom_device_policy(policy_id: str) -> str:
        """Delete a custom device settings policy. Note: requires a standard API token, not a cfut_ user token."""
        try:
            return api_delete(f"devices/policy/{policy_id}")
        except Exception as e:
            return f"Error deleting custom device policy: {e}"

    # ── Per-Profile Split Tunnels & Fallback Domains ──

    @mcp.tool()
    def get_custom_policy_split_tunnel_excludes(policy_id: str) -> str:
        """Get the split tunnel exclude list for a specific device policy."""
        try:
            return api_get(f"devices/policy/{policy_id}/exclude")
        except Exception as e:
            return f"Error getting policy split tunnel excludes: {e}"

    @mcp.tool()
    def set_custom_policy_split_tunnel_excludes(
        policy_id: str, excludes: list[dict[str, Any]]
    ) -> str:
        """Set the split tunnel exclude list for a specific device policy. Each item: {address: 'cidr', description: 'note', host: 'hostname'}."""
        try:
            return api_put(f"devices/policy/{policy_id}/exclude", excludes)
        except Exception as e:
            return f"Error setting policy split tunnel excludes: {e}"

    @mcp.tool()
    def get_custom_policy_split_tunnel_includes(policy_id: str) -> str:
        """Get the split tunnel include list for a specific device policy."""
        try:
            return api_get(f"devices/policy/{policy_id}/include")
        except Exception as e:
            return f"Error getting policy split tunnel includes: {e}"

    @mcp.tool()
    def set_custom_policy_split_tunnel_includes(
        policy_id: str, includes: list[dict[str, Any]]
    ) -> str:
        """Set the split tunnel include list for a specific device policy. Each item: {address: 'cidr', description: 'note', host: 'hostname'}."""
        try:
            return api_put(f"devices/policy/{policy_id}/include", includes)
        except Exception as e:
            return f"Error setting policy split tunnel includes: {e}"

    @mcp.tool()
    def get_custom_policy_fallback_domains(policy_id: str) -> str:
        """Get the local domain fallback list for a specific device policy."""
        try:
            return api_get(f"devices/policy/{policy_id}/fallback_domains")
        except Exception as e:
            return f"Error getting policy fallback domains: {e}"

    @mcp.tool()
    def set_custom_policy_fallback_domains(
        policy_id: str, domains: list[dict[str, Any]]
    ) -> str:
        """Set the local domain fallback list for a specific device policy. Each item: {suffix: 'domain', description: 'note', dns_server: ['ip']}."""
        try:
            return api_put(f"devices/policy/{policy_id}/fallback_domains", domains)
        except Exception as e:
            return f"Error setting policy fallback domains: {e}"

    # ── Device Posture ──

    @mcp.tool()
    def list_device_posture_rules() -> str:
        """List all device posture rules."""
        try:
            return api_get("devices/posture")
        except Exception as e:
            return f"Error listing device posture rules: {e}"

    @mcp.tool()
    def get_device_posture_rule(rule_id: str) -> str:
        """Get a single device posture rule."""
        try:
            return api_get(f"devices/posture/{rule_id}")
        except Exception as e:
            return f"Error getting device posture rule: {e}"

    @mcp.tool()
    def create_device_posture_rule(
        name: str,
        type: str,
        match: list[dict[str, Any]] | None = None,
        input: dict[str, Any] | None = None,
        description: str | None = None,
        schedule: str | None = None,
        expiration: str | None = None,
    ) -> str:
        """Create a device posture rule. Types: file, application, tanium, gateway, warp, disk_encryption, sentinelone, carbonblack, firewall, os_version, domain_joined, client_certificate, unique_client_id, kolide, tanium_s2s, crowdstrike_s2s, intune, workspace_one, sentinelone_s2s."""
        try:
            body: dict[str, Any] = {"name": name, "type": type}
            if match:
                body["match"] = match
            if input:
                body["input"] = input
            if description:
                body["description"] = description
            if schedule:
                body["schedule"] = schedule
            if expiration:
                body["expiration"] = expiration
            return api_post("devices/posture", body)
        except Exception as e:
            return f"Error creating device posture rule: {e}"

    @mcp.tool()
    def update_device_posture_rule(rule_id: str, updates: dict[str, Any]) -> str:
        """Update a device posture rule."""
        try:
            return api_put(f"devices/posture/{rule_id}", updates)
        except Exception as e:
            return f"Error updating device posture rule: {e}"

    @mcp.tool()
    def delete_device_posture_rule(rule_id: str) -> str:
        """Delete a device posture rule."""
        try:
            return api_delete(f"devices/posture/{rule_id}")
        except Exception as e:
            return f"Error deleting device posture rule: {e}"

    # ── Device Posture Integrations ──

    @mcp.tool()
    def list_device_posture_integrations() -> str:
        """List all device posture integrations (CrowdStrike, Tanium, etc.)."""
        try:
            return api_get("devices/posture/integration")
        except Exception as e:
            return f"Error listing posture integrations: {e}"

    @mcp.tool()
    def get_device_posture_integration(integration_id: str) -> str:
        """Get a single device posture integration."""
        try:
            return api_get(f"devices/posture/integration/{integration_id}")
        except Exception as e:
            return f"Error getting posture integration: {e}"

    @mcp.tool()
    def create_device_posture_integration(
        name: str,
        type: str,
        config: dict[str, Any],
        interval: str = "10m",
    ) -> str:
        """Create a device posture integration. Types: workspace_one, crowdstrike_s2s, uptycs, intune, kolide, tanium, sentinelone_s2s, custom_s2s."""
        try:
            return api_post(
                "devices/posture/integration",
                {"name": name, "type": type, "config": config, "interval": interval},
            )
        except Exception as e:
            return f"Error creating posture integration: {e}"

    @mcp.tool()
    def update_device_posture_integration(
        integration_id: str, updates: dict[str, Any]
    ) -> str:
        """Update a device posture integration."""
        try:
            return api_patch(
                f"devices/posture/integration/{integration_id}", updates
            )
        except Exception as e:
            return f"Error updating posture integration: {e}"

    @mcp.tool()
    def delete_device_posture_integration(integration_id: str) -> str:
        """Delete a device posture integration."""
        try:
            return api_delete(f"devices/posture/integration/{integration_id}")
        except Exception as e:
            return f"Error deleting posture integration: {e}"

    # ── Managed Networks ──

    @mcp.tool()
    def list_managed_networks() -> str:
        """List all managed networks (TLS-based network detection)."""
        try:
            return api_get("devices/networks")
        except Exception as e:
            return f"Error listing managed networks: {e}"

    @mcp.tool()
    def get_managed_network(network_id: str) -> str:
        """Get a single managed network."""
        try:
            return api_get(f"devices/networks/{network_id}")
        except Exception as e:
            return f"Error getting managed network: {e}"

    @mcp.tool()
    def create_managed_network(
        name: str,
        type: str = "tls",
        tls_sockaddr: str = "",
        sha256: str = "",
    ) -> str:
        """Create a managed network for location-aware device policies. type is 'tls'. tls_sockaddr is 'host:port' of a TLS endpoint on the network. sha256 is the 64-char hex SHA-256 fingerprint of that endpoint's certificate."""
        try:
            return api_post(
                "devices/networks",
                {
                    "name": name,
                    "type": type,
                    "config": {"tls_sockaddr": tls_sockaddr, "sha256": sha256},
                },
            )
        except Exception as e:
            return f"Error creating managed network: {e}"

    @mcp.tool()
    def update_managed_network(
        network_id: str, updates: dict[str, Any]
    ) -> str:
        """Update a managed network (name, type, config)."""
        try:
            return api_patch(f"devices/networks/{network_id}", updates)
        except Exception as e:
            return f"Error updating managed network: {e}"

    @mcp.tool()
    def delete_managed_network(network_id: str) -> str:
        """Delete a managed network."""
        try:
            return api_delete(f"devices/networks/{network_id}")
        except Exception as e:
            return f"Error deleting managed network: {e}"

    # ── WARP Override (Resilience) ──

    @mcp.tool()
    def get_warp_override_state() -> str:
        """Get the global WARP override disconnect state."""
        try:
            return api_get("devices/resilience/disconnect")
        except Exception as e:
            return f"Error getting WARP override state: {e}"

    @mcp.tool()
    def set_warp_override_state(disconnect: bool) -> str:
        """Set the global WARP override disconnect state (admin override)."""
        try:
            return api_post(
                "devices/resilience/disconnect", {"disconnect": disconnect}
            )
        except Exception as e:
            return f"Error setting WARP override state: {e}"

    # ── Revoke Devices ──

    @mcp.tool()
    def revoke_devices(device_ids: list[str]) -> str:
        """Revoke WARP client tokens for a list of device IDs."""
        try:
            return api_post("devices/revoke", device_ids)
        except Exception as e:
            return f"Error revoking devices: {e}"
