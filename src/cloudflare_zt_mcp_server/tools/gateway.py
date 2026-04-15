"""Gateway tools - rules, locations, lists, certificates, proxy endpoints, configuration."""

from typing import Any

from mcp.server.fastmcp import FastMCP

from cloudflare_zt_mcp_server.api_client import (
    api_get,
    api_post,
    api_put,
    api_patch,
    api_delete,
)


def register_gateway_tools(mcp: FastMCP) -> None:

    # ── Gateway Info ──

    @mcp.tool()
    def get_zero_trust_account() -> str:
        """Get Zero Trust account information."""
        try:
            return api_get("gateway")
        except Exception as e:
            return f"Error getting Zero Trust account: {e}"

    @mcp.tool()
    def create_zero_trust_account() -> str:
        """Create a Zero Trust account (enables Gateway for the account)."""
        try:
            return api_post("gateway")
        except Exception as e:
            return f"Error creating Zero Trust account: {e}"

    # ── Configuration ──

    @mcp.tool()
    def get_gateway_configuration() -> str:
        """Get the full Gateway account configuration."""
        try:
            return api_get("gateway/configuration")
        except Exception as e:
            return f"Error getting gateway configuration: {e}"

    @mcp.tool()
    def update_gateway_configuration(config: dict[str, Any]) -> str:
        """Replace the full Gateway account configuration."""
        try:
            return api_put("gateway/configuration", {"settings": config})
        except Exception as e:
            return f"Error updating gateway configuration: {e}"

    @mcp.tool()
    def patch_gateway_configuration(config: dict[str, Any]) -> str:
        """Partially update Gateway account configuration (only specified fields)."""
        try:
            return api_patch("gateway/configuration", {"settings": config})
        except Exception as e:
            return f"Error patching gateway configuration: {e}"

    # ── Rules ──

    @mcp.tool()
    def list_gateway_rules() -> str:
        """List all Gateway rules (DNS, HTTP, Network, Egress)."""
        try:
            return api_get("gateway/rules")
        except Exception as e:
            return f"Error listing gateway rules: {e}"

    @mcp.tool()
    def get_gateway_rule(rule_id: str) -> str:
        """Get a single Gateway rule."""
        try:
            return api_get(f"gateway/rules/{rule_id}")
        except Exception as e:
            return f"Error getting gateway rule: {e}"

    @mcp.tool()
    def create_gateway_rule(
        name: str,
        action: str,
        traffic: str | None = None,
        identity: str | None = None,
        device_posture: str | None = None,
        enabled: bool = True,
        description: str | None = None,
        filters: list[str] | None = None,
        precedence: int | None = None,
        rule_settings: dict[str, Any] | None = None,
    ) -> str:
        """Create a Gateway rule. Actions: allow, block, log, isolate, l4_override, egress, audit_ssh, resolve, quarantine, safesearch, ytrestricted, nosni, off, on."""
        try:
            body: dict[str, Any] = {
                "name": name,
                "action": action,
                "enabled": enabled,
            }
            if traffic:
                body["traffic"] = traffic
            if identity:
                body["identity"] = identity
            if device_posture:
                body["device_posture"] = device_posture
            if description:
                body["description"] = description
            if filters:
                body["filters"] = filters
            if precedence is not None:
                body["precedence"] = precedence
            if rule_settings:
                body["rule_settings"] = rule_settings
            return api_post("gateway/rules", body)
        except Exception as e:
            return f"Error creating gateway rule: {e}"

    @mcp.tool()
    def update_gateway_rule(rule_id: str, updates: dict[str, Any]) -> str:
        """Update a Gateway rule."""
        try:
            return api_put(f"gateway/rules/{rule_id}", updates)
        except Exception as e:
            return f"Error updating gateway rule: {e}"

    @mcp.tool()
    def delete_gateway_rule(rule_id: str) -> str:
        """Delete a Gateway rule."""
        try:
            return api_delete(f"gateway/rules/{rule_id}")
        except Exception as e:
            return f"Error deleting gateway rule: {e}"

    # ── Locations ──

    @mcp.tool()
    def list_gateway_locations() -> str:
        """List all Gateway locations (DNS resolver endpoints)."""
        try:
            return api_get("gateway/locations")
        except Exception as e:
            return f"Error listing gateway locations: {e}"

    @mcp.tool()
    def get_gateway_location(location_id: str) -> str:
        """Get a single Gateway location."""
        try:
            return api_get(f"gateway/locations/{location_id}")
        except Exception as e:
            return f"Error getting gateway location: {e}"

    @mcp.tool()
    def create_gateway_location(
        name: str,
        networks: list[dict[str, Any]] | None = None,
        client_default: bool = False,
        ecs_support: bool = False,
    ) -> str:
        """Create a Gateway location. Networks: [{'network': 'ip_cidr'}]."""
        try:
            body: dict[str, Any] = {
                "name": name,
                "client_default": client_default,
                "ecs_support": ecs_support,
            }
            if networks:
                body["networks"] = networks
            return api_post("gateway/locations", body)
        except Exception as e:
            return f"Error creating gateway location: {e}"

    @mcp.tool()
    def update_gateway_location(location_id: str, updates: dict[str, Any]) -> str:
        """Update a Gateway location."""
        try:
            return api_put(f"gateway/locations/{location_id}", updates)
        except Exception as e:
            return f"Error updating gateway location: {e}"

    @mcp.tool()
    def delete_gateway_location(location_id: str) -> str:
        """Delete a Gateway location."""
        try:
            return api_delete(f"gateway/locations/{location_id}")
        except Exception as e:
            return f"Error deleting gateway location: {e}"

    # ── Lists ──

    @mcp.tool()
    def list_gateway_lists(type: str | None = None) -> str:
        """List all Gateway lists (custom block/allow lists). Types: SERIAL, URL, DOMAIN, EMAIL, IP."""
        try:
            params: dict[str, Any] = {}
            if type:
                params["type"] = type
            return api_get("gateway/lists", params or None)
        except Exception as e:
            return f"Error listing gateway lists: {e}"

    @mcp.tool()
    def get_gateway_list(list_id: str) -> str:
        """Get a single Gateway list."""
        try:
            return api_get(f"gateway/lists/{list_id}")
        except Exception as e:
            return f"Error getting gateway list: {e}"

    @mcp.tool()
    def get_gateway_list_items(list_id: str) -> str:
        """Get all items in a Gateway list."""
        try:
            return api_get(f"gateway/lists/{list_id}/items")
        except Exception as e:
            return f"Error getting gateway list items: {e}"

    @mcp.tool()
    def create_gateway_list(
        name: str,
        type: str,
        items: list[dict[str, Any]] | None = None,
        description: str | None = None,
    ) -> str:
        """Create a Gateway list. Types: SERIAL, URL, DOMAIN, EMAIL, IP. Items: [{'value': 'example.com'}]."""
        try:
            body: dict[str, Any] = {"name": name, "type": type}
            if items:
                body["items"] = items
            if description:
                body["description"] = description
            return api_post("gateway/lists", body)
        except Exception as e:
            return f"Error creating gateway list: {e}"

    @mcp.tool()
    def update_gateway_list(list_id: str, updates: dict[str, Any]) -> str:
        """Update a Gateway list (name, description)."""
        try:
            return api_put(f"gateway/lists/{list_id}", updates)
        except Exception as e:
            return f"Error updating gateway list: {e}"

    @mcp.tool()
    def patch_gateway_list_items(
        list_id: str,
        append: list[dict[str, Any]] | None = None,
        remove: list[str] | None = None,
    ) -> str:
        """Append or remove items from a Gateway list."""
        try:
            body: dict[str, Any] = {}
            if append:
                body["append"] = append
            if remove:
                body["remove"] = remove
            return api_patch(f"gateway/lists/{list_id}", body)
        except Exception as e:
            return f"Error patching gateway list items: {e}"

    @mcp.tool()
    def delete_gateway_list(list_id: str) -> str:
        """Delete a Gateway list."""
        try:
            return api_delete(f"gateway/lists/{list_id}")
        except Exception as e:
            return f"Error deleting gateway list: {e}"

    # ── Certificates ──

    @mcp.tool()
    def list_gateway_certificates() -> str:
        """List all Gateway certificates for HTTP inspection."""
        try:
            return api_get("gateway/certificates")
        except Exception as e:
            return f"Error listing gateway certificates: {e}"

    @mcp.tool()
    def get_gateway_certificate(certificate_id: str) -> str:
        """Get a single Gateway certificate."""
        try:
            return api_get(f"gateway/certificates/{certificate_id}")
        except Exception as e:
            return f"Error getting gateway certificate: {e}"

    @mcp.tool()
    def create_gateway_certificate(validity_period_days: int = 1826) -> str:
        """Create a Gateway certificate for HTTPS inspection."""
        try:
            return api_post(
                "gateway/certificates",
                {"validity_period_days": validity_period_days},
            )
        except Exception as e:
            return f"Error creating gateway certificate: {e}"

    @mcp.tool()
    def delete_gateway_certificate(certificate_id: str) -> str:
        """Delete a Gateway certificate."""
        try:
            return api_delete(f"gateway/certificates/{certificate_id}")
        except Exception as e:
            return f"Error deleting gateway certificate: {e}"

    @mcp.tool()
    def activate_gateway_certificate(certificate_id: str) -> str:
        """Activate a Gateway certificate for use."""
        try:
            return api_post(f"gateway/certificates/{certificate_id}/activate")
        except Exception as e:
            return f"Error activating gateway certificate: {e}"

    @mcp.tool()
    def deactivate_gateway_certificate(certificate_id: str) -> str:
        """Deactivate a Gateway certificate."""
        try:
            return api_post(f"gateway/certificates/{certificate_id}/deactivate")
        except Exception as e:
            return f"Error deactivating gateway certificate: {e}"

    # ── Proxy Endpoints ──

    @mcp.tool()
    def list_gateway_proxy_endpoints() -> str:
        """List all Gateway proxy endpoints."""
        try:
            return api_get("gateway/proxy_endpoints")
        except Exception as e:
            return f"Error listing proxy endpoints: {e}"

    @mcp.tool()
    def get_gateway_proxy_endpoint(proxy_endpoint_id: str) -> str:
        """Get a single Gateway proxy endpoint."""
        try:
            return api_get(f"gateway/proxy_endpoints/{proxy_endpoint_id}")
        except Exception as e:
            return f"Error getting proxy endpoint: {e}"

    @mcp.tool()
    def create_gateway_proxy_endpoint(
        name: str, ips: list[str], subdomain: str | None = None
    ) -> str:
        """Create a Gateway proxy endpoint."""
        try:
            body: dict[str, Any] = {"name": name, "ips": ips}
            if subdomain:
                body["subdomain"] = subdomain
            return api_post("gateway/proxy_endpoints", body)
        except Exception as e:
            return f"Error creating proxy endpoint: {e}"

    @mcp.tool()
    def update_gateway_proxy_endpoint(
        proxy_endpoint_id: str, updates: dict[str, Any]
    ) -> str:
        """Update a Gateway proxy endpoint."""
        try:
            return api_patch(
                f"gateway/proxy_endpoints/{proxy_endpoint_id}", updates
            )
        except Exception as e:
            return f"Error updating proxy endpoint: {e}"

    @mcp.tool()
    def delete_gateway_proxy_endpoint(proxy_endpoint_id: str) -> str:
        """Delete a Gateway proxy endpoint."""
        try:
            return api_delete(f"gateway/proxy_endpoints/{proxy_endpoint_id}")
        except Exception as e:
            return f"Error deleting proxy endpoint: {e}"

    # ── Categories & App Types ──

    @mcp.tool()
    def list_gateway_categories() -> str:
        """List all Gateway content categories for use in rules."""
        try:
            return api_get("gateway/categories")
        except Exception as e:
            return f"Error listing gateway categories: {e}"

    @mcp.tool()
    def list_gateway_app_types() -> str:
        """List all Gateway application types for use in rules."""
        try:
            return api_get("gateway/app_types")
        except Exception as e:
            return f"Error listing gateway app types: {e}"

    # ── SSH Audit ──

    @mcp.tool()
    def get_gateway_ssh_audit_settings() -> str:
        """Get Gateway SSH audit settings."""
        try:
            return api_get("gateway/audit_ssh_settings")
        except Exception as e:
            return f"Error getting SSH audit settings: {e}"

    @mcp.tool()
    def update_gateway_ssh_audit_settings(public_key: str) -> str:
        """Update Gateway SSH audit settings with a public key."""
        try:
            return api_put(
                "gateway/audit_ssh_settings", {"public_key": public_key}
            )
        except Exception as e:
            return f"Error updating SSH audit settings: {e}"

    @mcp.tool()
    def rotate_gateway_ssh_seed() -> str:
        """Rotate the Gateway SSH seed."""
        try:
            return api_post("gateway/audit_ssh_settings/rotate_seed")
        except Exception as e:
            return f"Error rotating SSH seed: {e}"
