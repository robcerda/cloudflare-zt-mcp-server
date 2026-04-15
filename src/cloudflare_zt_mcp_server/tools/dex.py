"""DEX (Digital Experience Monitoring) tools - tests, fleet status, commands."""

from typing import Any

from mcp.server.fastmcp import FastMCP

from cloudflare_zt_mcp_server.api_client import api_get, api_post


def register_dex_tools(mcp: FastMCP) -> None:

    # ── DEX Tests (Device-Level) ──

    @mcp.tool()
    def list_dex_tests() -> str:
        """List all DEX tests configured on devices."""
        try:
            return api_get("devices/dex_tests")
        except Exception as e:
            return f"Error listing DEX tests: {e}"

    @mcp.tool()
    def get_dex_test(dex_test_id: str) -> str:
        """Get a single DEX test."""
        try:
            return api_get(f"devices/dex_tests/{dex_test_id}")
        except Exception as e:
            return f"Error getting DEX test: {e}"

    @mcp.tool()
    def create_dex_test(
        name: str,
        type: str,
        url: str,
        interval: str = "30m",
        enabled: bool = True,
        description: str | None = None,
    ) -> str:
        """Create a DEX test. Types: http, traceroute. URL is the target to test against."""
        try:
            from cloudflare_zt_mcp_server.api_client import api_post

            body: dict[str, Any] = {
                "name": name,
                "type": type,
                "data": {"host": url},
                "interval": interval,
                "enabled": enabled,
            }
            if description:
                body["description"] = description
            return api_post("devices/dex_tests", body)
        except Exception as e:
            return f"Error creating DEX test: {e}"

    @mcp.tool()
    def update_dex_test(dex_test_id: str, updates: dict[str, Any]) -> str:
        """Update a DEX test."""
        try:
            from cloudflare_zt_mcp_server.api_client import api_put

            return api_put(f"devices/dex_tests/{dex_test_id}", updates)
        except Exception as e:
            return f"Error updating DEX test: {e}"

    @mcp.tool()
    def delete_dex_test(dex_test_id: str) -> str:
        """Delete a DEX test."""
        try:
            from cloudflare_zt_mcp_server.api_client import api_delete

            return api_delete(f"devices/dex_tests/{dex_test_id}")
        except Exception as e:
            return f"Error deleting DEX test: {e}"

    # ── HTTP Tests ──

    @mcp.tool()
    def get_dex_http_test(
        test_id: str,
        time_start: str,
        time_end: str,
        interval: str = "minute",
        colo: str | None = None,
        device_id: str | None = None,
    ) -> str:
        """Get DEX HTTP test details with analytics. time_start/time_end in ISO 8601. interval: minute, hour."""
        try:
            params: dict[str, Any] = {
                "time_start": time_start,
                "time_end": time_end,
                "interval": interval,
            }
            if colo:
                params["colo"] = colo
            if device_id:
                params["device_id"] = device_id
            return api_get(f"dex/http-tests/{test_id}", params)
        except Exception as e:
            return f"Error getting HTTP test: {e}"

    @mcp.tool()
    def get_dex_http_test_percentiles(
        test_id: str,
        time_start: str,
        time_end: str,
        colo: str | None = None,
        device_id: str | None = None,
    ) -> str:
        """Get DEX HTTP test percentile metrics (p50, p90, p95, p99)."""
        try:
            params: dict[str, Any] = {
                "time_start": time_start,
                "time_end": time_end,
            }
            if colo:
                params["colo"] = colo
            if device_id:
                params["device_id"] = device_id
            return api_get(f"dex/http-tests/{test_id}/percentiles", params)
        except Exception as e:
            return f"Error getting HTTP test percentiles: {e}"

    # ── Traceroute Tests ──

    @mcp.tool()
    def get_dex_traceroute_test(
        test_id: str,
        time_start: str,
        time_end: str,
        interval: str = "minute",
        colo: str | None = None,
        device_id: str | None = None,
    ) -> str:
        """Get DEX traceroute test details."""
        try:
            params: dict[str, Any] = {
                "time_start": time_start,
                "time_end": time_end,
                "interval": interval,
            }
            if colo:
                params["colo"] = colo
            if device_id:
                params["device_id"] = device_id
            return api_get(f"dex/traceroute-tests/{test_id}", params)
        except Exception as e:
            return f"Error getting traceroute test: {e}"

    @mcp.tool()
    def get_dex_traceroute_test_percentiles(
        test_id: str,
        time_start: str,
        time_end: str,
        colo: str | None = None,
        device_id: str | None = None,
    ) -> str:
        """Get DEX traceroute test percentile metrics."""
        try:
            params: dict[str, Any] = {
                "time_start": time_start,
                "time_end": time_end,
            }
            if colo:
                params["colo"] = colo
            if device_id:
                params["device_id"] = device_id
            return api_get(f"dex/traceroute-tests/{test_id}/percentiles", params)
        except Exception as e:
            return f"Error getting traceroute test percentiles: {e}"

    @mcp.tool()
    def get_dex_traceroute_network_path(
        test_id: str,
        time_start: str,
        time_end: str,
        device_id: str,
    ) -> str:
        """Get the network path for a traceroute test."""
        try:
            params: dict[str, Any] = {
                "time_start": time_start,
                "time_end": time_end,
                "device_id": device_id,
            }
            return api_get(f"dex/traceroute-tests/{test_id}/network-path", params)
        except Exception as e:
            return f"Error getting traceroute network path: {e}"

    # ── Tests Overview ──

    @mcp.tool()
    def get_dex_tests_overview(
        time_start: str,
        time_end: str,
        page: int | None = None,
        per_page: int | None = None,
        colo: str | None = None,
    ) -> str:
        """Get an overview of all DEX tests with metrics summary."""
        try:
            params: dict[str, Any] = {
                "time_start": time_start,
                "time_end": time_end,
            }
            if page:
                params["page"] = page
            if per_page:
                params["per_page"] = per_page
            if colo:
                params["colo"] = colo
            return api_get("dex/tests/overview", params)
        except Exception as e:
            return f"Error getting DEX tests overview: {e}"

    @mcp.tool()
    def get_dex_tests_unique_devices(
        test_id: str,
        time_start: str,
        time_end: str,
    ) -> str:
        """Get unique device count for a DEX test."""
        try:
            params: dict[str, Any] = {
                "test_id": test_id,
                "time_start": time_start,
                "time_end": time_end,
            }
            return api_get("dex/tests/unique-devices", params)
        except Exception as e:
            return f"Error getting unique devices: {e}"

    # ── Fleet Status ──

    @mcp.tool()
    def get_dex_fleet_status_live(
        since_minutes: int = 10,
        page: int | None = None,
        per_page: int | None = None,
    ) -> str:
        """Get live fleet status showing WARP device states."""
        try:
            params: dict[str, Any] = {"since_minutes": since_minutes}
            if page:
                params["page"] = page
            if per_page:
                params["per_page"] = per_page
            return api_get("dex/fleet-status/live", params)
        except Exception as e:
            return f"Error getting fleet status: {e}"

    @mcp.tool()
    def get_dex_fleet_status_over_time(
        time_start: str,
        time_end: str,
    ) -> str:
        """Get historical fleet status over a time range."""
        try:
            params: dict[str, Any] = {
                "time_start": time_start,
                "time_end": time_end,
            }
            return api_get("dex/fleet-status/over-time", params)
        except Exception as e:
            return f"Error getting fleet status over time: {e}"

    @mcp.tool()
    def get_dex_fleet_status_devices(
        time_start: str,
        time_end: str,
        page: int | None = None,
        per_page: int | None = None,
    ) -> str:
        """Get detailed device status information."""
        try:
            params: dict[str, Any] = {
                "time_start": time_start,
                "time_end": time_end,
            }
            if page:
                params["page"] = page
            if per_page:
                params["per_page"] = per_page
            return api_get("dex/fleet-status/devices", params)
        except Exception as e:
            return f"Error getting fleet status devices: {e}"

    # ── Colos ──

    @mcp.tool()
    def list_dex_colos(
        time_start: str,
        time_end: str,
    ) -> str:
        """List Cloudflare colos that have been used by devices."""
        try:
            params: dict[str, Any] = {
                "time_start": time_start,
                "time_end": time_end,
            }
            return api_get("dex/colos", params)
        except Exception as e:
            return f"Error listing DEX colos: {e}"

    # ── Commands ──

    @mcp.tool()
    def list_dex_commands(
        page: int | None = None, per_page: int | None = None
    ) -> str:
        """List remote device commands."""
        try:
            params: dict[str, Any] = {}
            if page:
                params["page"] = page
            if per_page:
                params["per_page"] = per_page
            return api_get("dex/commands", params or None)
        except Exception as e:
            return f"Error listing DEX commands: {e}"

    @mcp.tool()
    def create_dex_command(
        device_id: str,
        command_type: str,
    ) -> str:
        """Initiate a remote command on a device. command_type: pcap, traceroute, digital_experience_monitoring."""
        try:
            return api_post(
                "dex/commands",
                {"device_id": device_id, "command_type": command_type},
            )
        except Exception as e:
            return f"Error creating DEX command: {e}"

    @mcp.tool()
    def list_dex_command_devices(
        page: int | None = None, per_page: int | None = None
    ) -> str:
        """List WARP-enabled devices available for remote commands."""
        try:
            params: dict[str, Any] = {}
            if page:
                params["page"] = page
            if per_page:
                params["per_page"] = per_page
            return api_get("dex/commands/devices", params or None)
        except Exception as e:
            return f"Error listing command devices: {e}"

    @mcp.tool()
    def get_dex_command_quota() -> str:
        """Get the command quota usage for the account."""
        try:
            return api_get("dex/commands/quota")
        except Exception as e:
            return f"Error getting command quota: {e}"

    # ── WARP Change Events ──

    @mcp.tool()
    def list_warp_change_events(
        time_start: str,
        time_end: str,
        device_id: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> str:
        """List WARP configuration change events (connects, disconnects, mode changes)."""
        try:
            params: dict[str, Any] = {
                "time_start": time_start,
                "time_end": time_end,
            }
            if device_id:
                params["device_id"] = device_id
            if page:
                params["page"] = page
            if per_page:
                params["per_page"] = per_page
            return api_get("dex/warp-change-events", params)
        except Exception as e:
            return f"Error listing WARP change events: {e}"
